function searchProgram(){

let keyword =
document.getElementById("searchInput")
.value.toLowerCase();

let rows =
document.querySelectorAll("#programTable tr");

rows.forEach(row => {

let text = row.innerText.toLowerCase();

if(text.includes(keyword))
row.style.display="";
else
row.style.display="none";

});

}