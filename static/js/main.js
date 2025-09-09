function highlight() {
    let url = window.location.href
    let nav_links = document.querySelectorAll('.nav-link')
    for (let i = 0; i < nav_links.length; i++) {
        if (url.includes(nav_links[i].href)) {
            let nav_link = nav_links[i]
            nav_link.classList.add('active')
            nav_link.ariaCurrent = "page"
            nav_link.href = '#'
        }
    }
}

window.addEventListener('DOMContentLoaded', highlight);
