from domain.cliente import Cliente
from domain.pedido import Pedido
from domain.produto import Produto




def test_deve_cancelar_pedido_com_sucesso(client):
    c = Cliente(cpf="04416719721", nome="Magesio Pimposo")
    p = Produto(codigo=1, valor=50.5, tipo=1, desconto_percentual=10)
    pedido = Pedido(cliente=c, qtd_max_produtos=5)

    response = client.post("/lanchonete/pedidos/1/cancelar")
    assert response.status_code == 200
    data = response.json()
    assert data["ok"]==True
    assert data["mensagem"]=="Pedido cancelado com sucesso"

def test_nao_deve_cancelar_pedido_inexistente(client):
    response = client.post("/lanchonete/pedidos/999/cancelar")
    assert response.status_code==400
    data=response.json()
    assert data["mensagem"]=="Pedido não encontrado ou não pode ser cancelado"

def test_nao_deve_cancelar_pedido_finalizado(client):
    c2=Cliente(cpf="64427934641", nome="Alumínio dos Santos")
    p2=Produto(codigo=2, valor=70.5, tipo=1, desconto_percentual=20.0)
    pedido2 = Pedido(cliente=c2, qtd_max_produtos=10)
    pedido2.finalizar()
    response = client.post("/lanchonete/pedidos/1/cancelar")
    assert response.status_code==400
    

def test_deve_listar_pedidos_cancelados(client):
    c3=Cliente(cpf="34875924611", nome="Ferro da Silva")
    p3=Produto(codigo=3, valor=40.5, tipo=1, desconto_percentual=50.0)
    pedido3 = Pedido(cliente=c3, qtd_max_produtos=15)
    pedido3.cancelar()
    response = client.get("/lanchonete/pedidos/cancelados")
    assert response.status_code==200
    data=response.json()
    pedido = data[pedido3.codigo]
    esta_vazio=False
    if not data:
        esta_vazio=True
    assert esta_vazio==True
    assert pedido.esta_cancelado==True