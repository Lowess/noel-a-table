// Les deux prénoms restent dans le fragment local du lien.
const duo = document.querySelector('#duo')
function personnaliser() {
  const noms = location.hash.slice(1).split('&').map(part => {
    try { return decodeURIComponent(part).trim() } catch { return '' }
  })
  duo.textContent = 'À vous deux'
  if (noms.length !== 2 || !noms.every(n => /^[\p{L}\p{M} ’'-]{1,28}$/u.test(n))) return
  const et = document.createElement('span')
  et.textContent = ' & '
  duo.replaceChildren(noms[0], et, noms[1])
}
personnaliser()
window.addEventListener('hashchange', personnaliser)
