const assert = require("node:assert/strict");
const test = require("node:test");
const {analyze} = require("./analyze.js");

test("bulk commits count toward activity but not co-change", () => {
  const files = analyze([
    {files:[["a",1,0],["b",2,1]]},
    {files:[["a",3,2]]},
    {files:[["a",0,1],...Array.from({length:30},(_,i)=>[String(i),1,0])]}
  ]);
  assert.equal(files[0].path,"a");
  assert.equal(files[0].touches,3);
  assert.equal(files[0].eligible,2);
  assert.equal(files[0].churn,7);
  assert.deepEqual([...files[0].pairs],[["b",1]]);
});
test("a path counts once per commit",()=>{
  const [a,b] = analyze([{files:[["a",1,0],["a",2,0],["b",1,0]]}]);
  assert.equal(a.touches,1);
  assert.equal(b.pairs.get("a"),1);
});
