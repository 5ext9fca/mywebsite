function fetch_list() {
    let url = '/ajax/file/list/' + window.location.href.split('/').slice(3).join('/')
    let list = document.getElementById('file-list')
    fetch(url)
        .then(response => response.json())
        .then(json => {
            var html = ''
            json.folders.forEach(folder => {
                html += `<li class="list-group-item">${folder.name}&nbsp;${folder.size}&nbsp;<a class="btn btn-primary" href="${window.location.href}/${folder.name}">查看</a></li>`
            })
            json.files.forEach(file => {
                html += `<li class="list-group-item">${file.name}&nbsp;${file.size}&nbsp;<a class="btn btn-primary" href="${window.location.href}/download/${file.name}">下载</a></li>`
            })
            list.innerHTML = html
        })
}

window.addEventListener('DOMContentLoaded', fetch_list)