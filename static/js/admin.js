

async function getAColumn(tableName, columnName) {
    try {
        const response = await fetch(`/admin/query-data/${tableName}/${columnName}`);
        if (!response.ok) {
            throw new Error('Failed to fetch column data from server');
        }
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching column data:', error);
        // 在这里处理错误情况，比如显示错误信息给用户
        return { 'error': error.message }; // 返回包含错误信息的对象
    }
}


function showKeysInfo(keysInfo) {
    const primaryKeys = keysInfo.primary_keys;
    const foreignKeys = keysInfo.foreign_keys;

    let message = 'Primary Keys:\n';
    primaryKeys.forEach(key => {
        message += `- ${key}\n`;
    });
    message += '\nForeign Keys:\n';
    for (const columnName in foreignKeys) {
        if (foreignKeys.hasOwnProperty(columnName)) {
            const foreignKey = foreignKeys[columnName];
            message += `- ${columnName} (references ${foreignKey.referenced_table}.${foreignKey.referenced_column})\n`;
        }
    }

    alert(message); // 使用浏览器原生的弹窗显示信息
}




function applyKeyStyles(keysInfo) {
    const primaryKeys = keysInfo.primary_keys;
    const foreignKeys = keysInfo.foreign_keys;

    // 应用主键样式
    primaryKeys.forEach(key => {
        const cells = document.querySelectorAll(`[data-column="${key}"]`);
        cells.forEach(cell => {
            cell.style.color = 'red'; // 设置为红色
            cell.setAttribute('isForeignKey', 'false'); // 标记为非外键
            cell.setAttribute('isPrimaryKey', 'true'); // 标记为主键
        });
    });

    // 应用外键样式
    for (const columnName in foreignKeys) {
        if (foreignKeys.hasOwnProperty(columnName)) {
            const foreignKey = foreignKeys[columnName];
            const referencedTable = foreignKey.referenced_table;
            const cells = document.querySelectorAll(`[data-column="${columnName}"]`);
            cells.forEach(cell => {
                // 在单元格内容后面加上引用表的名字
                cell.innerHTML += ` (${referencedTable})`;
                cell.setAttribute('isForeignKey', 'true'); // 标记为外键
                cell.setAttribute('isPrimaryKey', 'false'); // 标记为非主键
                cell.setAttribute('foreignTableName', referencedTable);
            });
        }
    }
}





// 添加新行
async function addNewRow(tableName) {
    const tableDiv = document.getElementById('data');
    const table = tableDiv.querySelector('table');

    if (!table) return; // 如果没有表格，退出

    const headerCells = Array.from(table.querySelector('thead').querySelectorAll('th'));
    const tbody = table.querySelector('tbody');
    const newRow = document.createElement('tr');

    for (const headerCell of headerCells) {
        const columnName = headerCell.getAttribute('data-column');
        const isForeignKey = headerCell.getAttribute('isForeignKey') === 'true';

        const cell = document.createElement('td');
        if (isForeignKey) {
            try {
                // 如果是外键列，调用 API 路由获取外键值
                const { column_name, data: foreignKeyValues } = await getAColumn(headerCell.getAttribute('foreignTableName'), columnName);

                // 创建下拉框并添加外键值作为选项
                const select = document.createElement('select');
                foreignKeyValues.forEach(value => {
                    const option = document.createElement('option');
                    option.value = value;
                    option.textContent = value;
                    select.appendChild(option);
                });
                cell.appendChild(select);
            } catch (error) {
                console.error('Error fetching foreign key values:', error);
                alert('Failed to fetch foreign key values: ' + error.message);
            }
        } else {
            // 如果不是外键列，则创建文本输入框
            const input = document.createElement('input');
            input.type = 'text';
            cell.appendChild(input);
        }
        newRow.appendChild(cell);
    }

    // 移除最后一个单元格，用于添加按钮
    newRow.lastElementChild.remove();

    // 创建添加按钮
    const addButtonCell = document.createElement('td');
    const addButton = document.createElement('button');
    addButton.textContent = 'Add';
    addButton.onclick = () => {
        const rowData = {};
        newRow.querySelectorAll('input, select').forEach((input, index) => {
            const columnName = headerCells[index].getAttribute('data-column');
            rowData[columnName] = input.value;
        });
        addData(tableDiv.getAttribute('data-table-name'), rowData);
    };
    addButtonCell.appendChild(addButton);
    newRow.appendChild(addButtonCell);

    tbody.appendChild(newRow);
}

// 添加数据到服务器
function addData(tableName, data) {
    fetch(`/add-data/${tableName}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
        .then(response => response.json())
        .then(result => {
            if (result.success) {
                console.log('Data added:', result);
                getData(tableName); // 重新获取数据并渲染到页面上
            } else {
                console.error('Error adding data:', result.message);
            }
        })
        .catch(error => {
            console.error('Error adding data:', error);
        });
}



// 删除行函数
function deleteRow(row, rowData, tableName) {
    alert('deleteclicked');
    if (confirm('Are you sure you want to delete this row?')) {
        fetch(`/admin/delete-data/${tableName}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ original_data: rowData }),
        })
            .then(response => response.json())
            .then(result => {
                if (result.success) {
                    alert('Row deleted successfully');
                    // 重新获取数据并渲染
                    getData(tableName);
                } else {
                    alert('Failed to delete row: ' + result.message);
                }
            })
            .catch(error => {
                console.error('Error deleting row:', error);
                alert('Error deleting row: ' + error);
            });
    }
}

// 使行可编辑
async function makeRowEditable(row, tableName) {
    const cells = row.querySelectorAll('td');
    const originalData = {}; // 保存原始数据
    const updatedData = {}; // 保存更新后的数据

    // 获取表头单元格
    const headerCells = Array.from(row.parentNode.parentNode.querySelector('thead').querySelectorAll('th'));

    // 获取主键信息
    // 收集原始数据
    cells.forEach((cell, index) => {
        const columnName = headerCells[index].getAttribute('data-column');
        originalData[columnName] = cell.textContent;
    });
    // 移除删除按钮
    row.lastElementChild.remove();

    for (const [index, headerCell] of headerCells.entries()) {
        const cell = cells[index];
        const columnName = headerCell.getAttribute('data-column');
        if (headerCells[index].getAttribute('isPrimaryKey') === 'true') {
        } else if (headerCell.getAttribute('isForeignKey') === 'true') {
            // 如果是外键列，调用 API 路由获取外键值
            try {
                const { data: foreignKeyValues } = await getAColumn(headerCell.getAttribute('foreignTableName'), columnName);
                const select = document.createElement('select');
                //const foreignKeyValues = ['a', 'b'];
                foreignKeyValues.forEach(value => {
                    const option = document.createElement('option');
                    option.value = value;
                    option.textContent = value;
                    select.appendChild(option);
                });
                // 清空单元格并添加下拉框
                cell.textContent = '';
                cell.appendChild(select);
            } catch (error) {
                console.error('Error fetching foreign key values:', error);
                alert('Failed to fetch foreign key values: ' + error.message);
            }
        } else {
            const input = document.createElement('input');
            input.type = 'text';
            input.value = cell.textContent;
            input.style.width = 'auto'; // 自动调整宽度
            // 监听输入框的变化，收集更新后的数据
            input.addEventListener('input', () => {
                updatedData[columnName] = input.value;
            });
            // 清空单元格并添加输入框
            cell.textContent = '';
            cell.appendChild(input);
        }

    }
    // 添加提交按钮
    const submitButtonCell = document.createElement('td');
    const submitButton = document.createElement('button');
    submitButton.textContent = 'Submit';

    // 双击事件监听器，点击提交按钮后移除
    const dblClickHandler = (event) => {
        event.stopPropagation();
    };
    row.addEventListener('dblclick', dblClickHandler, true);

    submitButton.onclick = () => {
        submitUpdatedData(tableName, originalData, updatedData);
        row.removeEventListener('dblclick', dblClickHandler, true);
        row.addEventListener('dblclick', () => makeRowEditable(row, tableName));
    };

    submitButtonCell.appendChild(submitButton);
    row.appendChild(submitButtonCell);

}
// 检查数据是否有变化
function hasDataChanged(originalData, updatedData) {
    for (let key in updatedData) {
        if (updatedData[key] !== originalData[key]) {
            return true;
        }
    }
    return false;
}
// 提交更新后的数据
function submitUpdatedData(tableName, originalData, updatedData) {
    if (!hasDataChanged(originalData, updatedData)) {
        alert('No changes detected. Please make changes before submitting.');
        getData(tableName);
        return;
    }

    fetch(`/admin/update-data/${tableName}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ original_data: originalData, updated_data: updatedData }),
    })
        .then(response => response.json())
        .then(result => {
            if (result.success) {
                alert('Data updated successfully');
                // 重新获取数据并渲染
                getData(tableName);
            } else {
                alert('Failed to update data: ' + result.message);
            }
        })
        .catch(error => {
            console.error('Error updating data:', error);
            alert('Error updating data: ' + error);
        });
}
// 获取表格数据
function getData(tableName) {
    // 发送GET请求获取数据
    fetch(`/admin/${tableName}`)
        .then(response => response.json())
        .then(data => {
            // 渲染数据到页面上
            renderData(data);

            // 获取主键和外键信息
            fetch(`/admin/keys-info/${tableName}`)
                .then(response => response.json())
                .then(keysInfo => {
                    // 在渲染数据时根据主键和外键信息设置样式
                    applyKeyStyles(keysInfo);
                })
                .catch(error => {
                    console.error('Error fetching keys info:', error);
                });
        })
        .catch(error => {
            console.error('Error fetching data:', error);
        });
}

// 渲染数据到页面
function renderData(data) {
    const tableDiv = document.getElementById('data');
    tableDiv.innerHTML = ''; // 清空原有内容

    const searchDiv = document.getElementById('searchDiv');
    
    if (data.data.length === 0) {
        searchDiv.style.display = 'none';
        return;
    } else {
        searchDiv.style.display = 'block';
    }

    // 创建表格元素
    const table = document.createElement('table');
    table.classList.add('data-table');
    tableDiv.setAttribute('data-table-name', data.table_name); // 设置表格名称

    // 创建表头
    const thead = document.createElement('thead');
    const headerRow = document.createElement('tr');

    // 使用 JSON 文件中的 column_names 顺序来创建表头
    data.column_names.forEach(columnName => {
        const th = document.createElement('th');
        th.textContent = columnName;
        th.setAttribute('data-column', columnName); // 设置 data-column 参数
        headerRow.appendChild(th);
    });

    headerRow.appendChild(document.createElement('th')); // 空列用于添加删除按钮
    thead.appendChild(headerRow);
    table.appendChild(thead);

    // 创建表格内容
    const tbody = document.createElement('tbody');
    data.data.forEach(rowData => {
        const row = document.createElement('tr');
        data.column_names.forEach(columnName => {
            const cell = document.createElement('td');
            cell.textContent = rowData[columnName];
            row.appendChild(cell);
        });

        // 添加删除按钮单元格
        const deleteCell = document.createElement('td');
        const deleteButton = document.createElement('button');
        deleteButton.textContent = 'Delete';
        deleteButton.addEventListener('click', () => {
            deleteRow(row, rowData, data.table_name);
        });
        deleteCell.appendChild(deleteButton);
        row.appendChild(deleteCell);

        // 添加双击事件监听器
        row.addEventListener('dblclick', () => {
            makeRowEditable(row, data.table_name);
        });

        tbody.appendChild(row);
    });
    table.appendChild(tbody);

    // 将表格添加到页面中
    tableDiv.appendChild(table);

    // 设置是否显示添加新行按钮
    const buttonsDiv = document.getElementById('buttons');
    buttonsDiv.innerHTML = ''; // 清空原有按钮

    const addNewRowButton = document.createElement('button');
    addNewRowButton.textContent = 'Add New Row';
    addNewRowButton.addEventListener('click', () => addNewRow(data.table_name));
    buttonsDiv.appendChild(addNewRowButton);
}

// 搜索表格
function searchTable() {
    const searchInput = document.getElementById('searchInput').value.toLowerCase();
    const table = document.querySelector('.data-table');
    const rows = table.querySelectorAll('tbody tr');

    rows.forEach(row => {
        const cells = Array.from(row.querySelectorAll('td'));
        const matches = cells.some(cell => cell.textContent.toLowerCase().includes(searchInput));
        if (matches) {
            row.style.display = '';
        } else {
            row.style.display = 'none';
        }
    });
}
