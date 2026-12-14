from pathlib import Path
p=Path('app/src/main/assets/index.html')
s=p.read_text()
def sub(old,new):
 global s
 assert s.count(old)==1, old
 s=s.replace(old,new,1)
sub("function render(){applyTheme();",Path('training.js').read_text()+"\nfunction render(){applyTheme();")
sub("Profile:profile,Arena:arena","Profile:profile,Arena:arena,Training:trainingView")
sub("let a=b.dataset.action,id=b.dataset.id;if(!a)return;","let a=b.dataset.action,id=b.dataset.id;if(!a)return;if(a.startsWith('train-')){trainingClick(a,id);return;}if(a==='toggle'&&id==='workout'&&s.training?.days?.[dateKey()]?.finished){toast('Workout logged in Training Arena');return;}")
sub("if(!['introform','questform','profileform','reminderform'].includes(e.target.id))return;","if(['trainingplan','trainingcustom','trainingset'].includes(e.target.id)){e.preventDefault();trainingSubmit(e.target.id);return;}if(!['introform','questform','profileform','reminderform'].includes(e.target.id))return;")
sub("setInterval(()=>{updateClock();","setInterval(()=>{updateClock();if(tab==='Training')trainingTick();")
p.write_text(s)
g=Path('app/build.gradle')
s=g.read_text()
import re
s=re.sub(r'versionCode\s+\d+', 'versionCode 3',s)
s=re.sub(r'versionName\s+["\x27][^"\x27]+["\x27]', 'versionName "0.3.0"',s)
g.write_text(s)
