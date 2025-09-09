window.addEventListener('load', () => {
    let form = document.getElementById('file-upload')

    function file_upload() {
        let url = '/ajax/form/file/upload/'
        
        let FD = new FormData(form)
    
        if (FD.get('file').name == '') {
            alert('请选择文件')
            return
        }

        if (FD.get('filename') == '') {
            FD.set('filename', FD.get('file').name)
        }
    
        if (FD.get('password') == '') {
            alert('密码不能为空')
            return
        }
    
        fetch(url, {
            method: 'POST',
            body: FD
        })
        .then((res) => res.json())
        .then((res) => {
            if (res.success == true) {
                window.location.href = res.redirect
            } else {
                alert(res.error)
            }
        })
    }

    form.addEventListener('submit', (e) => {
        e.preventDefault()
        file_upload()
    })
})
