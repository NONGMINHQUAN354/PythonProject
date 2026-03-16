// Lưu danh sách chương trình
let programs = JSON.parse(localStorage.getItem("programs")) || [
    {id:1, name:"Công nghệ thông tin", code:"7480201"},
    {id:2, name:"Quản trị kinh doanh", code:"7340101"}
];

// Hiển thị danh sách
function loadPrograms(){

    let table = document.querySelector("table");

    table.innerHTML = `
        <tr>
        <th>ID</th>
        <th>Tên chương trình</th>
        <th>Mã ngành</th>
        <th>Sửa</th>
        <th>Xóa</th>
        </tr>
    `;

    programs.forEach((p,index)=>{

        table.innerHTML += `
        <tr>
        <td>${p.id}</td>
        <td>${p.name}</td>
        <td>${p.code}</td>

        <td>
        <button onclick="editProgram(${index})">
        Sửa
        </button>
        </td>

        <td>
        <button onclick="deleteProgram(${index})">
        Xóa
        </button>
        </td>

        </tr>
        `;
    });

}

// Xóa chương trình
function deleteProgram(index){

    if(confirm("Bạn có chắc muốn xóa?")){

        programs.splice(index,1);

        localStorage.setItem("programs",
        JSON.stringify(programs));

        loadPrograms();
    }

}

// Sửa chương trình
function editProgram(index){

    let newName = prompt(
        "Nhập tên chương trình mới",
        programs[index].name
    );

    if(newName){

        programs[index].name = newName;

        localStorage.setItem(
            "programs",
            JSON.stringify(programs)
        );

        loadPrograms();
    }

}

// Khi trang mở
window.onload = loadPrograms;