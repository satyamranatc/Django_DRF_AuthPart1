window.addEventListener('DOMContentLoaded', () => {
    
    let userData = JSON.parse(localStorage.getItem('userData'));

    if(!userData)
    {
        window.location.href = "../Auth/Auth.html"; 
    }
    
});