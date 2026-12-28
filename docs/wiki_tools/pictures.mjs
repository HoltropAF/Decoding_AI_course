// Takes every screenshot in docs/wiki/images: the dashboard on a phone, in light colours. They all
// have the same size, 360 by 640 with 8 clear at both sides (a phone of 390 wide, made a little
// smaller), so that they line up in rows of three. The two called wide-… show a computer screen.
//   npm install --no-save puppeteer-core
//   CHROME_PATH=/path/to/chrome node docs/wiki_tools/pictures.mjs [names…]
// Add --out=<folder> for another place.
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'
import { fileURLToPath, pathToFileURL } from 'node:url'

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..')
const args = process.argv.slice(2), option = name => args.find(arg => arg.startsWith(`--${name}=`))?.split('=')[1]
const out = option('out') || path.join(root, 'docs/wiki/images')
const puppeteer = createRequire(path.join(process.env.PUPPETEER_FROM || root, 'x.js'))('puppeteer-core')

// `at` is the page. `do` lists what to click (a CSS selector, or "=Text"), or [selector, text to
// type]. `to` scrolls something to the top, `marks` numbers what the text talks about.
export const pictures = {
  route: { at: 'start', to: '=The route', up: 100 },
  start: { at: 'start', marks: ['=Begin with the orientation', '#menu'], to: '=New to AI? Start', up: 470 },
  menu: { at: 'start', do: ['#menu', '=›General'] },
  module: { at: 'm1.guide', marks: ['=1Chapter', '=2Try it', '=✎ Notes', '=▶ Read aloud'] },
  'wide-start': { at: 'start', wide: true },
  'wide-chapter': { at: 'm1.guide', wide: true },
  parts: { at: 'm1.guide', to: '=1. ', up: 90 },
  chapter: { at: 'm1.guide', do: ['=2. '], to: '=2. ', up: 90 },
  'pause-and-think': { at: 'm1.guide', do: ['=1. ', 'details.think summary'], to: 'details.think', up: 110 },
  'in-practice': { at: 'm2.guide', do: ['=2. '], to: '=In practice', up: 90 },
  word: { at: 'dict.token', to: '=← All words', up: 100 },
  exercise: { at: 'm1.exercise', to: '=Try it: catch', up: 90 },
  measure: { at: 'm1.exercise', do: ['=Measure it'] },
  selfcheck: { at: 'm1.selfcheck', to: '.fc-card', up: 150 },
  'selfcheck-back': { at: 'm1.selfcheck', do: ['=Turn the card'], to: '.fc-card', up: 150 },
  questions: { at: 'm1.selfcheck', to: '=To talk over', up: 90 },
  wrapup: { at: 'm1.progress', do: ['=You can explain in your own words'], to: '=Done when', up: 90 },
  notes: { at: 'notes', do: ['=✎ Edit', ['textarea', 'Next session: how many of the ten references were real?']] },
  preferences: { at: 'prefs' },
  dictionary: { at: 'dict', do: [['#main input', 'attention']], to: '#main input', up: 90 },
  search: { at: 'find.hallucination' },
  cookbook: { at: 'res.cookbook' },
  tools: { at: 'res.tools' },
  timeline: { at: 'res.timeline' },
  'track-a': { at: 'm6.materials' },
  'evaluation-plan': { at: 'm6.selfcheck' },
  hackathon: { at: 'm6.guide' },
  slides: { at: 'm1.slides' },
  references: { at: 'res.references' },
  biology: { at: 'm5b.guide' },
  about: { at: 'res.about' },
}

const sleep = ms => new Promise(done => setTimeout(done, ms))

// In the page: finds a selector, or the smallest visible thing that starts with a text.
const find = what => {
  const visible = element => element.checkVisibility?.({ checkOpacity: true }) && element.getBoundingClientRect().width > 0
  if (!what.startsWith('=')) return [...document.querySelectorAll(what)].find(visible)
  const clean = text => (text || '').replace(/\s+/g, ' ').trim(), all = [...document.querySelectorAll('button,a,summary,label,h1,h2,h3,h4,p,strong,[role=tab],[role=button]')].filter(visible)
  return all.find(element => clean(element.textContent) === what.slice(1)) || all.find(element => clean(element.textContent).startsWith(what.slice(1))) || all.filter(element => element.textContent.includes(what.slice(1))).at(-1)
}

async function take(browser, name) {
  const { at, do: actions = [], marks = [], to, up = 14, wide } = pictures[name]
  const context = await browser.createBrowserContext(), page = await context.newPage()
  page.setDefaultTimeout(9000)
  await page.setViewport(wide ? { width: 1280, height: 800, deviceScaleFactor: 1.5 } : { width: 390, height: 693, deviceScaleFactor: 2, isMobile: true, hasTouch: true })
  await page.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }, { name: 'prefers-reduced-motion', value: 'reduce' }])
  await page.evaluateOnNewDocument(looking => { window.look = (0, eval)(`(${looking})`) }, find.toString())
  await page.goto(`${pathToFileURL(path.join(root, 'course/dashboard.html'))}#${at}`, { waitUntil: 'load' })
  await page.evaluate(() => document.fonts.ready)
  await sleep(900)
  for (const action of actions) {
    const [what, text] = [].concat(action)
    const handle = await page.waitForFunction(target => window.look(target), {}, what).catch(() => { throw new Error(`cannot find ${what}`) })
    if (text) await handle.evaluate((field, value) => { Object.getOwnPropertyDescriptor(Object.getPrototypeOf(field), 'value').set.call(field, value); field.dispatchEvent(new Event('input', { bubbles: true })); field.dispatchEvent(new Event('change', { bubbles: true })) }, text)
    else await handle.evaluate(element => element.click())
    await sleep(500)
  }
  if (to && !await page.evaluate((target, above) => {
    const element = window.look(target)
    if (element) scrollTo({ top: element.getBoundingClientRect().top + scrollY - above, behavior: 'instant' })
    return !!element
  }, to, up)) throw new Error(`cannot scroll to ${to}`)
  await sleep(600)
  await page.evaluate(() => document.activeElement?.blur())
  await page.addStyleTag({ content: '*{caret-color:transparent!important}::-webkit-scrollbar{display:none}' })
  const missing = await page.evaluate(targets => targets.filter((target, index) => {
    const element = window.look(target)
    if (!element) return true
    const box = element.getBoundingClientRect(), left = Math.max(3, box.left - 3), top = Math.max(3, box.top - 3), right = Math.min(innerWidth - 3, box.right + 3), bottom = Math.min(innerHeight - 3, box.bottom + 3)
    const layer = document.createElement('div')
    layer.innerHTML = `<i style="position:fixed;box-sizing:border-box;left:${left}px;top:${top}px;width:${right - left}px;height:${bottom - top}px;border:2px solid #dfa066;border-radius:10px;z-index:99998"></i><b style="position:fixed;left:${Math.max(2, left - 7)}px;top:${Math.max(2, top - 9)}px;width:18px;height:18px;border-radius:50%;background:#dfa066;color:#2a2420;font:700 11px/18px sans-serif;text-align:center;z-index:99999">${index + 1}</b>`
    ;(document.querySelector('dialog[open]') || document.body).append(layer)
    return false
  }), marks)
  if (missing.length) throw new Error(`cannot mark ${missing}`)
  const shot = await page.screenshot({ encoding: 'base64', captureBeyondViewport: false }), frame = await context.newPage()
  const [width, height, side] = wide ? [1280, 800, 0] : [360, 640, 8]
  await frame.setViewport({ width: width + 2 * side, height, deviceScaleFactor: wide ? 1.5 : 2 })
  await frame.setContent(`<style>*{margin:0;box-sizing:border-box}div{position:relative;width:${width}px;height:${height}px;margin:0 ${side}px;border-radius:22px;overflow:hidden}img{display:block;width:100%;height:100%}div:after{content:"";position:absolute;inset:0;border:1.5px solid #b9d0d3;border-radius:22px}</style><div><img src="data:image/png;base64,${shot}"></div>`)
  await sleep(150)
  fs.writeFileSync(path.join(out, `${name}.png`), await frame.screenshot({ omitBackground: true }))
  await context.close()
}

const names = args.filter(arg => !arg.startsWith('--')), queue = names.length ? names : Object.keys(pictures)
const browser = await puppeteer.launch({ executablePath: process.env.CHROME_PATH, headless: true, args: ['--allow-file-access-from-files'] })
fs.mkdirSync(out, { recursive: true })
await Promise.all([1, 2, 3, 4].map(async () => { for (let name; (name = queue.shift());) await take(browser, name).catch(error => { console.error(`${name}: ${error.message}`); process.exitCode = 1 }) }))
await browser.close()
