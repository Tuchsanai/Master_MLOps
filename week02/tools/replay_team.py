"""Rebuild team_history.json with Git in disposable local repositories only."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def simulate(choice):
    with TemporaryDirectory() as temp:
        root = Path(temp)
        env = {k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", LC_ALL="C",
                   GIT_ALLOW_PROTOCOL="file", GIT_ATTR_NOSYSTEM="1")
        def git(who,*args,conflict=False):
            proc = subprocess.run(["git",*args], cwd=root/who, env=env,
                                  capture_output=True, text=True, encoding="utf8")
            if proc.returncode != int(conflict):
                raise RuntimeError((args,proc.stdout,proc.stderr))
            return proc.stdout.strip()

        git(".", "init","--bare","-b","main","hub")
        git(".", "init","-b","main","Min")
        git("Min","remote","add","origin",str(root/"hub"))
        ids=[]
        states=[]
        people=["Min","hub","Ploy","Non"]
        def config(person):
            git(person,"config","user.name",person)
            git(person,"config","user.email",person.lower()+"@example.com")
            assert git(person,"config","--get","user.name")==person

        def snapshot():
            row=[]
            for person in people:
                if not (root/person).exists():
                    row.append(None)
                    continue
                refs={}
                for item in git(person,"for-each-ref","--format=%(refname:short) %(objectname)","refs/heads").splitlines():
                    name,h=item.split()
                    refs[name]=ids.index(h)+1
                row.append([git(person,"symbolic-ref","--short","HEAD"),refs])
            states.append(row)

        def edit(person,val,report=True):
            code=f"threshold = {val}\nspam = p >= threshold\n"
            if report:
                code+='print("Blocked:", spam.sum())\n'
            (root/person/"train.py").write_bytes(code.encode())
        def commit(person,msg):
            stamp=f"2026-01-12T09:{len(ids)*5:02}:00+07:00"
            env.update(GIT_AUTHOR_DATE=stamp,GIT_COMMITTER_DATE=stamp)
            git(person,"add","train.py")
            git(person,"commit","-m",msg)
            ids.append(git(person,"rev-parse","HEAD"))
            snapshot()
        def send(person):
            git(person,"push","-u","origin","main")
            snapshot()
        def receive(person):
            git(person,"pull","--ff-only")
            snapshot()
        def join(person):
            git(".","clone",str(root/"hub"),person)
            config(person)
            snapshot()

        config("Min")
        snapshot()
        edit("Min","0.50",False)
        commit("Min","Filter spam")
        edit("Min","0.50")
        commit("Min","Count blocked mail")
        send("Min")
        join("Ploy")
        edit("Min","0.60")
        commit("Min","Tune threshold to 0.60")
        send("Min")
        receive("Ploy")
        join("Non")
        git("Non","switch","-c","tune")
        snapshot()
        edit("Non","0.70")
        assert "+threshold = 0.70" in git("Non","diff","--","train.py")
        snapshot()
        commit("Non","Try 0.70")
        edit("Ploy","0.80")
        commit("Ploy","Use 0.80")
        send("Ploy")
        git("Non","switch","main")
        receive("Non")
        git("Non","merge","tune",conflict=True)
        assert "UU train.py" in git("Non","status","--short")
        assert "<<<<<<< HEAD" in git("Non","diff")
        snapshot()
        edit("Non",choice)
        commit("Non","Resolve threshold")
        assert git("Non","log","-1","--format=%P").split()==[ids[4],ids[3]]
        send("Non")
        receive("Min")
        receive("Ploy")
        for person in people:
            assert set(git(person,"rev-list","main").split())==set(ids)
        return {"ids":ids,"states":states}

if __name__=="__main__":
    a,b=simulate("0.70"),simulate("0.80")
    assert a["states"]==b["states"] and a["ids"][:5]==b["ids"][:5] and a["ids"][5]!=b["ids"][5]
    a["other"]=b["ids"][5]
    Path(__file__).with_name("team_history.json").write_bytes((json.dumps(a,indent=2)+"\n").encode())
    print(len(a["states"]), "states verified", a["ids"], a["other"])
