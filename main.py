import os

# The judged text is a complete Node program (main.mjs), kept lean:
# one split, one Set, one join; size-change test = single hash per row.
TEXT = """// main.mjs — dedupe CSV rows, first occurrence wins
import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
mkdirSync('/output',{recursive:true});
const ids=process.argv[2]?[process.argv[2]]
  :readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
for(const id of ids){
  const text=readFileSync(`/input/${id}.in`,'utf8');
  if(!text){writeFileSync(`/output/${id}.out`,'');continue;}
  const lines=text.split('\\n');
  if(lines.at(-1)==='')lines.pop(); // ignore single trailing empty line
  const seen=new Set(),out=[lines[0]]; // header once, unchanged
  for(let i=1;i<lines.length;i++){
    const n=seen.size;seen.add(lines[i]);
    if(seen.size!==n)out.push(lines[i]); // new row: keep, in order
  }
  writeFileSync(`/output/${id}.out`,out.join('\\n')+'\\n');
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
