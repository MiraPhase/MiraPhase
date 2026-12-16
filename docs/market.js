// All projects and links are in the HTML, including when scripting is off.
(() => {
  'use strict'
  const $ = selector => document.querySelector(selector)
  const stalls = Array.from(document.querySelectorAll('.grid .stall'))
  const filters = Array.from(document.querySelectorAll('.filters button'))
  const lang = document.documentElement.lang === 'en'
  const toggle = $('#language')
  const switchLink = toggle.getAttribute('href')
  const hasGroup = (item, name) => name === 'all' || item.dataset.groups.split(' ').includes(name)
  let active = ''
  let stack = []
  let last = null

  function filter(name) {
    if (active === name) return
    active = name
    stack = []
    stalls.forEach(item => { item.hidden = !hasGroup(item, name) })
    filters.forEach(b => b.setAttribute('aria-pressed', String(name === b.dataset.group)))
    const count = stalls.filter(item => !item.hidden).length
    $('#status').textContent = lang ? count + ' projects shown.' : '正在显示 ' + count + ' 件作品。'
  }

  function applyLocation() {
    const key = location.hash.slice(1)
    const group = filters.find(b => b.dataset.group === key)
    filter(group ? key : 'all')
    toggle.href = switchLink + location.hash
  }

  filters.forEach(button => button.addEventListener('click', () => {
    const key = button.dataset.group
    const fragment = key === 'all' ? '' : '#' + key
    if (location.hash !== fragment) {
      try {
        history.replaceState(null, '', location.href.split('#')[0] + fragment)
      } catch (_) {
        location.hash = fragment
      }
    }
    applyLocation()
  }))
  $('.filters').hidden = false
  applyLocation()
  window.addEventListener('hashchange', applyLocation)

  const dialog = $('#pick')
  if (typeof dialog.showModal !== 'function') return
  const choose = $('#choose')
  const panel = $('#picked')

  function nextStall() {
    if (stack.length === 0) {
      stack = stalls.filter(item => !item.hidden)
      for (let i = stack.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1))
        ;[stack[i], stack[j]] = [stack[j], stack[i]]
      }
      if (stack.length > 1 && stack[stack.length - 1] === last) stack.unshift(stack.pop())
    }
    last = stack.pop()
    const item = last.cloneNode(true)
    item.dataset.art = last.id
    item.removeAttribute('id')
    item.querySelector('h3').id = 'picktitle'
    item.querySelector('.whisper').hidden = false
    item.querySelector('.pitch').remove()
    item.querySelectorAll('img').forEach(img => { img.loading = 'eager' })
    if (last.id === 'mira-fm') {
      item.querySelectorAll('.display, .play').forEach(a => { a.hash = 'letter-7' })
    }
    panel.replaceChildren(item)
    if (!dialog.open) dialog.showModal()
    dialog.scrollTop = 0
  }

  choose.hidden = false
  panel.setAttribute('aria-live', 'polite')
  choose.addEventListener('click', nextStall)
  $('#again').addEventListener('click', nextStall)
  $('#close').addEventListener('click', () => dialog.close())
  dialog.addEventListener('close', () => {
    panel.replaceChildren()
    choose.focus({ preventScroll: true })
  })
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return
    const box = dialog.getBoundingClientRect()
    if (event.clientY < box.top || event.clientY > box.bottom ||
        event.clientX < box.left || event.clientX > box.right) dialog.close()
  })
})()
