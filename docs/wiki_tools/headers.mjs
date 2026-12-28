// Draws the header of each wiki page: the network from the banner, with one node opened.
//   npm install --no-save puppeteer-core @fontsource/open-sans
//   CHROME_PATH=/path/to/chrome node docs/wiki_tools/headers.mjs
import fs from 'node:fs'
import path from 'node:path'
import process from 'node:process'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'), need = createRequire(path.join(process.env.PUPPETEER_FROM || root, 'x.js')), fonts = createRequire(path.join(process.env.FONTS_FROM || root, 'x.js'))
const puppeteer = need('puppeteer-core')
const font = (name, file) => `@font-face{font-family:${name};font-weight:700;src:url(data:font/woff2;base64,${fs.readFileSync(fonts.resolve(file), 'base64')})}`
const css = `<style>*{margin:0}svg{display:block}${font('Open', '@fontsource/open-sans/files/open-sans-latin-700-normal.woff2')}${font('Open', '@fontsource/open-sans/files/open-sans-latin-400-normal.woff2').replace('700', '400')}</style>`
const svg = body => `<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="340" viewBox="0 0 1600 340"><defs><clipPath id="r"><rect width="1600" height="340" rx="36"/></clipPath></defs><g clip-path="url(#r)">${body}</g></svg>`

const W='#fff',O='#dfa066',n=(x,y,r=9,c=W)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`, l=(p)=>`<path d="${p}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>`;

// Title, line, and the drawing inside the opened node.
const pages = {
 using:['Using the course','Reading, trying, and keeping your notes',l('M0-42C-22-60-52-60-72-52V48C-52 40-22 42 0 58C22 42 52 40 72 48V-52C52-60 22-60 0-42V58')+n(0,-42,13,O)],
 inside:['What’s inside','Eleven modules, and what else is in there',l('M-66-40H30M-66 0H66M-66 40H8')+n(-66,-40,13)+n(-66,0,13,O)+n(-66,40,13)],
 group:['Running a group','Better together, with coffee',l('M0-34L-52 36M0-34L52 36M-52 36H52')+n(0,-38,27)+n(-54,38,27)+n(54,38,27)+n(0,-38,12,O)],
 troubleshooting:['Troubleshooting','When something gets in the way',`<circle cx="-12" cy="-12" r="46" fill="none" stroke="#fff" stroke-width="11"/>`+l('M24 24L64 64')+l('M-28-22c0-22 34-22 34 0 0 14-17 14-17 28')+n(-11,20,7,O)],
 tools:['Optional tools','For the curious, none of it required',l('M-56 56L14-14')+`<path d="M58-34a34 34 0 1 1-24-24l-18 20 4 18 20 4Z" fill="#fff"/>`+n(-52,52,14,O)],
 developer:['Developer guide','How it is built, and how to change it',l('M-34-34L-68 0L-34 34M34-34L68 0L34 34M14-48L-14 48')+n(-68,0,12,O)+n(68,0,12,O)],
};
const net=[[1000,40],[1075,118],[1128,52],[1035,262],[1118,304],[1210,40],[1420,38],[1500,82],[1572,30],[1548,214],[1470,312],[1250,318]],E=[[0,1],[1,2],[1,3],[3,4],[2,5],[5,6],[6,7],[7,8],[7,9],[9,10],[10,11],[4,11],[8,9]];
const draw = ([t,s,d])=>svg(`<defs><linearGradient id="g" x2="1" y2=".3"><stop stop-color="#f8fcfb"/><stop offset="1" stop-color="#c5e3e8"/></linearGradient></defs><rect width="1600" height="340" fill="url(#g)"/>${E.map(([a,b])=>`<path d="M${net[a]}L${net[b]}" stroke="#8fbcc1" stroke-width="4"/>`).join('')}<path d="M1118 304L1250 200M1128 52L1240 120M1420 38L1360 120M1548 214L1400 190M1470 312L1380 230" stroke="#8fbcc1" stroke-width="4"/>${net.map((p,i)=>`<circle cx="${p[0]}" cy="${p[1]}" r="${i%3?8:11}" fill="${i===7||i===3?'#dfa066':'#62a3ae'}"/>`).join('')}<rect x="1205" y="65" width="210" height="210" rx="50" fill="#0f5b6b"/><g transform="translate(1310 170)">${d}</g><text x="80" y="168" font-size="88" font-family="Open" font-weight="700" fill="#0f5b6b" letter-spacing="-2">${t}</text><text x="84" y="234" font-size="42" font-family="Gel" font-style="italic" fill="#2b4850">${s}</text>`);

const browser = await puppeteer.launch({ executablePath: process.env.CHROME_PATH, headless: true })
const page = await browser.newPage()
await page.setViewport({ width: 1600, height: 340 })
for (const [name, header] of Object.entries(pages)) {
  await page.setContent(css + draw(header))
  await page.evaluate(() => document.fonts.ready)
  await page.screenshot({ path: path.join(root, `docs/wiki/images/header-${name}.png`), omitBackground: true })
}
await browser.close()
