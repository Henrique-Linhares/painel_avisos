const carregarAvisos = () => {
    const url = "http://127.0.0.1:5050/avisos";

    fetch(url)
        .then(response => response.json())
        .then(dados => {
            $("#list").empty(); 

            $.each(dados, (index, item) => {
                let classeDestaque = item.titulo.includes("Prova") ? "importante" : "";
                
                let novoItem = `
                    <li class="${classeDestaque}">
                        <strong>${item.id}</strong> - ${item.titulo} 
                        <br><small>${item.descricao}</small>
                    </li>`;
                $("#list").append(novoItem);
            });
        })
        .catch(error => console.error("Erro ao buscar avisos:", error));
};

$("#carregarLista").on("click", carregarAvisos);
$("#atualizarAvisos").on("click", carregarAvisos);