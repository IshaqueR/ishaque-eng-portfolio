// Playfair Cipher Implementation in JavaScript

const alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'; // Skip J

function generateAlpha(key) {
    key = key.toUpperCase().replace(/J/g, 'I');
    let goodkey = [];
    for (let char of key) {
        if (alphabet.includes(char)) {
            goodkey.push(char);
        }
    }
    let alpha = [];
    for (let char of goodkey) {
        if (!alpha.includes(char)) {
            alpha.push(char);
        }
    }
    for (let char of alphabet) {
        if (!alpha.includes(char)) {
            alpha.push(char);
        }
    }
    return alpha;
}

function preparePlaintext(plaintext) {
    plaintext = plaintext.toUpperCase().replace(/J/g, 'I');
    let msg = [];
    for (let char of plaintext) {
        if (alphabet.includes(char)) {
            msg.push(char);
        }
    }
    for (let i = 0; i < msg.length - 1; i += 2) {
        if (msg[i] === msg[i + 1]) {
            msg.splice(i + 1, 0, 'X');
        }
    }
    if (msg.length % 2 === 1) {
        msg.push('X');
    }
    return msg;
}

function createTextMatrix(key) {
    let alpha = generateAlpha(key);
    let matrix = [];
    for (let i = 0; i < 5; i++) {
        matrix[i] = [];
        for (let j = 0; j < 5; j++) {
            matrix[i][j] = alpha[i * 5 + j];
        }
    }
    return matrix;
}

function getPosition(char, matrix) {
    for (let r = 0; r < matrix.length; r++) {
        for (let c = 0; c < matrix[0].length; c++) {
            if (matrix[r][c] === char) {
                return [r, c];
            }
        }
    }
    return null;
}

function playfairEncrypt(key, plaintext) {
    let matrix = createTextMatrix(key);
    let msg = preparePlaintext(plaintext);
    let encrypted = [];
    for (let i = 0; i < msg.length; i += 2) {
        let [r1, c1] = getPosition(msg[i], matrix);
        let [r2, c2] = getPosition(msg[i + 1], matrix);
        if (r1 === r2) {
            c1 = (c1 + 1) % 5;
            c2 = (c2 + 1) % 5;
        } else if (c1 === c2) {
            r1 = (r1 + 1) % 5;
            r2 = (r2 + 1) % 5;
        } else {
            [c1, c2] = [c2, c1];
        }
        encrypted.push(matrix[r1][c1]);
        encrypted.push(matrix[r2][c2]);
    }
    return encrypted.join('');
}

function playfairDecrypt(key, ciphertext) {
    let matrix = createTextMatrix(key);
    let msg = ciphertext.toUpperCase().split('');
    let decrypted = [];
    for (let i = 0; i < msg.length; i += 2) {
        let [r1, c1] = getPosition(msg[i], matrix);
        let [r2, c2] = getPosition(msg[i + 1], matrix);
        if (r1 === r2) {
            c1 = (c1 - 1 + 5) % 5;
            c2 = (c2 - 1 + 5) % 5;
        } else if (c1 === c2) {
            r1 = (r1 - 1 + 5) % 5;
            r2 = (r2 - 1 + 5) % 5;
        } else {
            [c1, c2] = [c2, c1];
        }
        decrypted.push(matrix[r1][c1]);
        decrypted.push(matrix[r2][c2]);
    }
    return decrypted.join('').replace(/X$/, ''); // Remove trailing X if added
}

function displayMatrix(matrix) {
    let matrixDiv = document.getElementById('matrix');
    matrixDiv.innerHTML = '';
    for (let row of matrix) {
        let rowDiv = document.createElement('div');
        rowDiv.className = 'matrix-row';
        for (let cell of row) {
            let cellDiv = document.createElement('div');
            cellDiv.className = 'matrix-cell';
            cellDiv.textContent = cell;
            rowDiv.appendChild(cellDiv);
        }
        matrixDiv.appendChild(rowDiv);
    }
}

document.getElementById('encrypt-btn').addEventListener('click', function() {
    let key = document.getElementById('key').value;
    let plaintext = document.getElementById('plaintext').value;
    let ciphertext = playfairEncrypt(key, plaintext);
    document.getElementById('ciphertext').value = ciphertext;
    let matrix = createTextMatrix(key);
    displayMatrix(matrix);
});

document.getElementById('decrypt-btn').addEventListener('click', function() {
    let key = document.getElementById('key').value;
    let ciphertext = document.getElementById('ciphertext').value;
    let decrypted = playfairDecrypt(key, ciphertext);
    document.getElementById('decrypted').value = decrypted;
    let matrix = createTextMatrix(key);
    displayMatrix(matrix);
});