function fetch_list() {
    let url = '/ajax/web/list/'
    let list = document.getElementById('web-list')
    fetch(url)
        .then(response => response.json())
        .then(json => {
            var html = ''
            json.webs.forEach(web => {
                html += `<li class="list-group-item">${web.title}&nbsp;<a class="btn btn-primary" href="${web.url}">查看</a></li>`
            })
            list.innerHTML = html
        })
}

window.addEventListener('DOMContentLoaded', fetch_list)