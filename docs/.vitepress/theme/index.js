// The guide's theme: the default VitePress theme, plus the draft notice,
// the Show sources button, sample frame sizing and the icon and pattern filters.
import DefaultTheme from 'vitepress/theme'
import { h, ref, onMounted, watch, nextTick, defineComponent } from 'vue'
import { useRoute } from 'vitepress'
import './custom.css'

// Sizes the sample frames, runs the Desktop and Mobile buttons, and filters the icon and pattern lists.
let listening = false

function measure(frame) {
  try { frame.contentWindow.postMessage('clarityMeasure', '*') } catch (err) {}
}

function fitPage(frame) {
  const fig = frame.closest('.sample-page')
  if (!fig) return
  const box = frame.parentElement
  const height = Number(frame.dataset.h || 0)
  if (fig.classList.contains('is-mobile')) { frame.style.transform = ''; box.style.height = ''; return }
  if (!box.clientWidth) return
  const scale = Math.min(1, box.clientWidth / 1200)
  frame.style.transform = 'scale(' + scale + ')'
  box.style.height = Math.ceil(height * scale) + 'px'
}

function filter(inputId, itemSelector, groupSelector, noteId, noun) {
  const input = document.getElementById(inputId)
  if (!input || input.dataset.bound) return
  input.dataset.bound = '1'
  const items = Array.from(document.querySelectorAll(itemSelector))
  const groups = groupSelector ? Array.from(document.querySelectorAll(groupSelector)) : []
  const note = document.getElementById(noteId)
  input.addEventListener('input', () => {
    const q = input.value.trim().toLowerCase()
    let shown = 0
    items.forEach((item) => {
      const hit = !q || (item.dataset.search || '').includes(q)
      item.hidden = !hit
      if (hit) shown++
    })
    groups.forEach((g) => { g.hidden = !g.querySelector(itemSelector + ':not([hidden])') })
    if (note) note.textContent = q ? (shown ? shown + ' ' + noun + (shown === 1 ? ' matches' : 's match') : 'No ' + noun + 's match. Try another word') : ''
  })
}

function initGuide() {
  if (typeof window === 'undefined') return
  if (!listening) {
    listening = true
    window.addEventListener('message', (e) => {
      if (!e.data || typeof e.data.clarityHeight !== 'number') return
      document.querySelectorAll('.sample iframe').forEach((f) => {
        if (f.contentWindow !== e.source) return
        f.style.height = Math.ceil(e.data.clarityHeight) + 'px'
        f.dataset.h = e.data.clarityHeight
        fitPage(f)
      })
    })
    window.addEventListener('resize', () => document.querySelectorAll('.sample-page iframe').forEach(fitPage))
  }
  document.querySelectorAll('.sample iframe').forEach((f) => {
    if (!f.dataset.bound) { f.dataset.bound = '1'; f.addEventListener('load', () => measure(f)) }
    measure(f)
  })
  document.querySelectorAll('.sample').forEach((fig) => {
    if (fig.dataset.bound) return
    fig.dataset.bound = '1'
    const buttons = fig.querySelectorAll('.view-btn')
    buttons.forEach((b) => b.addEventListener('click', () => {
      buttons.forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'))
      fig.classList.toggle('is-mobile', !!b.dataset.width)
      const f = fig.querySelector('iframe')
      fitPage(f)
      measure(f)
    }))
  })
  filter('icon-filter-input', '.icon-tile', '.icon-group', 'icon-results', 'icon')
  filter('finder-input', '.finder tbody tr', null, 'finder-results', 'pattern')
}

const DRAFT = `<strong>Draft.</strong> Samples use theme version 2.15.1 (update ab1a89d, December 1, 2026). Sample text is made up. Questions for the theme team are in the <a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" rel="noopener" target="_blank">question tracker</a>.`
const LEGEND = ` <li><span class="src src-wsg">Web Style Guide</span>B.C. Web Style Guide</li> <li><span class="src src-bcds">Design System</span>B.C. Design System</li> <li><span class="src src-theme">Theme</span>Theme code and notes</li> <li><span class="src src-rec">Recommendation</span>Not yet confirmed</li> `

const DraftNotice = defineComponent({
  setup() {
    const on = ref(false)
    const apply = (value) => document.documentElement.classList.toggle('show-sources', value)
    onMounted(() => {
      try { on.value = localStorage.getItem('clarity-guide-sources') === 'on' } catch (err) {}
      apply(on.value)
    })
    const toggle = () => {
      on.value = !on.value
      apply(on.value)
      try { localStorage.setItem('clarity-guide-sources', on.value ? 'on' : 'off') } catch (err) {}
    }
    return () => h('div', { class: 'guide-notice' }, [
      h('div', { class: 'draft' }, [
        h('p', { innerHTML: DRAFT }),
        h('button', { type: 'button', class: 'toggle', 'aria-pressed': on.value ? 'true' : 'false', onClick: toggle }, on.value ? 'Hide sources' : 'Show sources')
      ]),
      h('ul', { class: 'legend', 'aria-label': 'Source tags', innerHTML: LEGEND })
    ])
  }
})

const Layout = defineComponent({
  setup() {
    const route = useRoute()
    const refresh = () => nextTick(() => { initGuide(); setTimeout(initGuide, 150) })
    onMounted(refresh)
    watch(() => route.path, refresh)
    return () => h(DefaultTheme.Layout, null, { 'doc-before': () => h(DraftNotice) })
  }
})

export default {
  extends: DefaultTheme,
  Layout
}
