const produtos = [
    { nome: "Bisteca", imagem: "images/bisteca.jpg", descricao: "Bisteca suína grelhada com especiarias" },
    { nome: "Toscana", imagem: "images/Toscana.jpg", descricao: "Linguiça toscana assada na brasa" },
    { nome: "Fígado acebolado", imagem: "images/figado.jpg", descricao: "Fígado bovido acebolado no ponto certo" },
    { nome: "Carne moída", imagem: "images/carne_moida.jpg", descricao: "Carne moída temperada com cebola e alho" },
    { nome: "Pernil", imagem: "images/pernil.jpg", descricao: "Pernil suíno assado com crosta crocante" },
    { nome: "Ovo", imagem: "images/ovo.jpg", descricao: "Ovos fritos ou cozidos conforme preferência" },
    { nome: "Frango à parmegiana", imagem: "images/Frango_a_parmegiana.jpg", descricao: "Frango empanado com molho de tomate e queijo" },
    { nome: "Frango à milanesa", imagem: "images/frango_a_milanesa.jpg", descricao: "Frango empanado crocante estilo milanesa" },
    { nome: "Feijoada", imagem: "images/feijoada.jpg", descricao: "Feijoada completa com todos os acompanhamentos" },
    { nome: "Frango ao molho", imagem: "images/Frango_ao_molho.jpg", descricao: "Frango desfiado ao molho especial da casa" }
];

const extras = [
    { nome: "Batata Frita", preco: 8.00, imagem: "images/batata_frita.jpg", descricao: "Batata frita crocante dourada" },
    { nome: "Ovo Extra", preco: 5.00, imagem: "images/ovo.jpg", descricao: "Ovo extra para complementar seu prato" },
    { nome: "Salada", preco: 6.00, imagem: "images/Salada.jpg", descricao: "Salada fresca com folhas verdes e tomate" },
    { nome: "Queijo Extra", preco: 4.00, imagem: "images/queijo_extra.jpg", descricao: "Queijo mussarela derretido extra" },
    { nome: "Bacon", preco: 7.00, imagem: "images/bacon.jpg", descricao: "Bacon crocante fumegante" },
    { nome: "Molho Especial", preco: 3.00, imagem: "images/molho_especial.jpg", descricao: "Molho especial da casa" }
];

const bebidas = [
    { nome: "Coca-Cola 350ml", preco: 5.00, imagem: "images/coca_cola_350ml.png", descricao: "Refrigerante Coca-Cola lata 350ml" },
    { nome: "Guaraná Antarctica 350ml", preco: 4.50, imagem: "images/Guaraná Antarctica 350ml.jpg", descricao: "Refrigerante Guaraná Antarctica lata 350ml" },
    { nome: "Fanta Laranja 350ml", preco: 4.50, imagem: "images/Fanta Laranja 350ml.jpg", descricao: "Refrigerante Fanta Laranja lata 350ml" },
    { nome: "Água Mineral 500ml", preco: 3.00, imagem: "images/Água Mineral 500ml.jpg", descricao: "Água mineral sem gás 500ml" },
    { nome: "Suco de Laranja 300ml", preco: 6.00, imagem: "images/Suco de Laranja 300ml.jpg", descricao: "Suco natural de laranja 300ml" },
    { nome: "Cerveja Heineken 350ml", preco: 7.00, imagem: "images/Cerveja Heineken 350ml.jpg", descricao: "Cerveja Heineken lata 350ml" }
];

const listaProdutos = document.getElementById("produtos");
const listaCarrinho = document.getElementById("lista-carrinho");
const totalSpan = document.getElementById("total");
const finalizarBtn = document.getElementById("finalizar");

let carrinho = [];
let total = 0;

// Função para carregar imagens com tratamento de erro
function carregarImagem(imgElement, url) {
    imgElement.src = url;
    imgElement.onerror = function() {
        this.src = 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop'; // Imagem padrão para erro
        this.alt = 'Imagem indisponível';
    };
}

produtos.forEach(produto => {
    const card = document.createElement("div");
    card.className = "produto";
    
    let descricao = "";
    if (produto.nome !== "Feijoada") {
        descricao = `<small style='color: #666; font-size: 0.9em;'>${produto.descricao}</small>`;
    }
    
    card.innerHTML = `
        <img src="${produto.imagem}" alt="${produto.nome}" class="produto-imagem" onerror="this.src='https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop'">
        <h3>${produto.nome}</h3>
        ${descricao}
        <p>R$ 20,00</p>
        <button onclick="adicionarCarrinho('${produto.nome}', 20.00)">Adicionar</button>
    `;
    
    // Adiciona descrição para feijoada também
    if (produto.nome === "Feijoada") {
        card.querySelector('h3').insertAdjacentHTML('afterend', `<small style='color: #666; font-size: 0.9em;'>${produto.descricao}</small>`);
    }
    
    listaProdutos.appendChild(card);
});

// Create bebidas section
const bebidasSection = document.createElement("section");
bebidasSection.className = "bebidas";
bebidasSection.innerHTML = `<h2>Bebidas</h2><div id="lista-bebidas" class="produtos"></div>`;
listaProdutos.parentNode.insertBefore(bebidasSection, listaProdutos.nextSibling);

const listaBebidas = document.getElementById("lista-bebidas");
bebidas.forEach(bebida => {
    const card = document.createElement("div");
    card.className = "produto";
    card.innerHTML = `
        <img src="${bebida.imagem}" alt="${bebida.nome}" class="produto-imagem" onerror="this.src='https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop'">
        <h3>${bebida.nome}</h3>
        <small style='color: #666; font-size: 0.9em;'>${bebida.descricao}</small>
        <p>R$ ${bebida.preco.toFixed(2)}</p>
        <button onclick="adicionarCarrinho('${bebida.nome}', ${bebida.preco})">Adicionar</button>
    `;
    listaBebidas.appendChild(card);
});

// Create extras section
const extrasSection = document.createElement("section");
extrasSection.className = "extras";
extrasSection.innerHTML = `<h2>Extras</h2><div id="lista-extras" class="produtos"></div>`;
listaProdutos.parentNode.insertBefore(extrasSection, bebidasSection.nextSibling);

const listaExtras = document.getElementById("lista-extras");
extras.forEach(extra => {
    const card = document.createElement("div");
    card.className = "produto";
    card.innerHTML = `
        <img src="${extra.imagem}" alt="${extra.nome}" class="produto-imagem" onerror="this.src='https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop'">
        <h3>${extra.nome}</h3>
        <small style='color: #666; font-size: 0.9em;'>${extra.descricao}</small>
        <p>R$ ${extra.preco.toFixed(2)}</p>
        <button onclick="adicionarCarrinho('${extra.nome}', ${extra.preco})">Adicionar</button>
    `;
    listaExtras.appendChild(card);
});

function adicionarCarrinho(item, preco) {
    carrinho.push({ item, preco });
    atualizarCarrinho();
}

function atualizarCarrinho() {
    listaCarrinho.innerHTML = "";
    total = carrinho.reduce((sum, item) => sum + item.preco, 0);
    carrinho.forEach((item, index) => {
        const li = document.createElement("li");
        li.innerHTML = `
            ${item.item} - R$ ${item.preco.toFixed(2)}
            <button class="remover-btn" onclick="removerItem(${index})" title="Remover item">×</button>
        `;
        listaCarrinho.appendChild(li);
    });
    totalSpan.textContent = total.toFixed(2);
    const formaPagamento = document.getElementById("forma-pagamento").value;
    const endereco = document.getElementById("endereco-entrega").value.trim();
    
    if (!endereco) {
        alert("Por favor, informe seu endereço de entrega!");
        document.getElementById("endereco-entrega").focus();
        return;
    }
    
    const mensagem = encodeURIComponent(
        "Olá! Gostaria de pedir:\n" + 
        carrinho.map(i => "- " + i.item + " (R$ " + i.preco.toFixed(2) + ")").join("\n") + 
        `\n\nTotal: R$ ${total.toFixed(2)}` +
        `\n\nForma de pagamento: ${formaPagamento}` +
        `\n\nEndereço de entrega: ${endereco}`
    );
    finalizarBtn.href = `https://wa.me/13978125566?text=${mensagem}`;
}

function removerItem(index) {
    carrinho.splice(index, 1);
    atualizarCarrinho();
}

// Adiciona validação de imagens ao carregar a página
window.addEventListener('load', function() {
    const imagens = document.querySelectorAll('.produto-imagem');
    imagens.forEach(img => {
        img.onerror = function() {
            this.src = 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=300&h=200&fit=crop';
            this.alt = 'Imagem do prato indisponível';
        };
    });
});
