/** Check SVG text bounds and PNG decoding using the local rendering browser. */
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const project=path.resolve(root,'../..');
const module=pathToFileURL(path.join(project,'.cache/architecture-tools/node_modules/puppeteer/lib/esm/puppeteer/puppeteer.js')).href;
const {default: puppeteer}=await import(module);
const config=JSON.parse(await fs.readFile(path.join(root,'tools/puppeteer-config.json'),'utf8'));
const browser=await puppeteer.launch({...config,headless:true});
const manifest=JSON.parse(await fs.readFile(path.join(root,'diagrams/manifest.json'),'utf8'));
const results=[];
try {
 const page=await browser.newPage();
 for (const item of manifest) {
  await page.goto(pathToFileURL(path.join(root,item.svg)).href);
  await page.evaluate(()=>document.fonts.ready);
  const check=await page.evaluate(()=>{
   const svg=document.querySelector('svg');
   const b=svg.getBoundingClientRect();
   const overflow=[];
   const nodes=[...svg.querySelectorAll('text')];
   for (const node of nodes) {
    const r=node.getBoundingClientRect();
    if (r.width&&r.height&&(r.x<b.x-1||r.y<b.y-1||r.right>b.right+1||r.bottom>b.bottom+1)) overflow.push(node.textContent);
   }
   return {text_elements:nodes.length,overflow,foreign_objects:svg.querySelectorAll('foreignObject').length,width:b.width,height:b.height};
  });
  const png=pathToFileURL(path.join(root,item.png)).href;
  await page.goto(png);
  const decoded=await page.evaluate(()=>{
   const img=document.querySelector('img');return !!(img?.complete&&img.naturalWidth&&img.naturalHeight);
  });
  results.push({stem:item.stem,...check,png_decoded:decoded,passed:check.text_elements>0&&!check.overflow.length&&!check.foreign_objects&&decoded});
 }
} finally {await browser.close();}
const report={generated_at:new Date().toISOString(),scope:'Text inside SVG viewport, no foreignObject, PNG browser decode; does not prove absence of every label/edge overlap',passed:results.every(x=>x.passed),diagrams:results};
await fs.writeFile(path.join(root,'validation/svg-layout.json'),JSON.stringify(report,null,2)+'\n');
for(const x of results)console.log(x.stem,x.passed?'PASS':'FAIL',x.overflow);
process.exitCode=report.passed?0:1;
