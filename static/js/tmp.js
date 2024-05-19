const tableDiv = document.getElementById('data');
const table = tableDiv.querySelector('table');
// 获取表头单元格
const headerCells = Array.from(row.parentNode.parentNode.querySelector('thead').querySelectorAll('th'));
if (!table) return; // 如果没有表格，退出

const tbody = table.querySelector('tbody');
const newRow = document.createElement('tr');
// 遍历表头单元格
for (const headerCell of headerCells) {

    const columnName = headerCell.getAttribute('data-column');
    const isForeignKey = headerCell.getAttribute('isForeignKey') === 'true';

    const cell = document.createElement('td');
    if (isForeignKey) {
        // 如果是外键列，调用 API 路由获取外键值
        // 使用 API 路由查询外键值
        const response = fetch(`/query-data/${tableName}/${columnName}`);
        if (!response.ok) {
            throw new Error('Failed to fetch foreign key values');
        }
        const { data: foreignKeyValues } = response.json();

        // 创建下拉框并添加外键值作为选项
        const select = document.createElement('select');
        foreignKeyValues.forEach(value => {
            const option = document.createElement('option');
            option.value = value;
            option.textContent = value;
            select.appendChild(option);
        });
        cell.appendChild(select);
    }
    else {
        // 如果不是外键列，则创建文本输入框
        const input = document.createElement('input');
        input.type = 'text';
        cell.appendChild(input);
    }
    newRow.appendChild(cell);

}


// 创建添加按钮
const addButtonCell = document.createElement('td');
const addButton = document.createElement('button');
addButton.textContent = 'Add';
addButton.onclick = () => {
    const rowData = {};
    newRow.querySelectorAll('input').forEach((input, index) => {
        rowData[columnNames[index]] = input.value;
    });
    addData(rowData);
};
addButtonCell.appendChild(addButton);
newRow.appendChild(addButtonCell);

tbody.appendChild(newRow);