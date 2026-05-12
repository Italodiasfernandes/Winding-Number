import random


class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Aresta:
    def __init__(self, inicio, fim):
        self.inicio = Ponto(*inicio)
        self.fim = Ponto(*fim)

#     def esta_a_esquerda(self, p):
#         return (self.fim.x - self.inicio.x) * (p.y - self.inicio.y) - (
#             p.x - self.inicio.x
#         ) * (self.fim.y - self.inicio.y)


class Poligono:
    def __init__(self, vertices):
        self.vertices = vertices

    def _arestas(self):
        n = len(self.vertices)
        return [Aresta(self.vertices[i], self.vertices[(i + 1) % n]) for i in range(n)]

    # Ponto: x: 314 | y: 301
    # INICIO x: 277 | y: 277
    # FIM x: 57 | y: 57

    def winding_number(self, p: Ponto):
        wn = 0  # Inicia o contador como 0
        print(f"Ponto: x: {p.x} | y: {p.y}")
        for aresta in self._arestas():
            aresta_esta_a_direita_e_dentro_de_y = (
                (p.y >= aresta.inicio.y and p.y <= aresta.fim.y)
            or (p.y <= aresta.fim.y and p.y >= aresta.inicio.y)
            ) and (p.x >= aresta.inicio.x and p.x >= aresta.fim.x)
            # ponto_esta_na_mesma_altura_da_aresta = p.y >= aresta.inicio.y and p.y <= 
            
            print(f"INICIO x: {aresta.inicio.x} | y: {aresta.inicio.x}\nFIM x: {aresta.fim.x} | y: {aresta.fim.x}\n{aresta_esta_a_direita_e_dentro_de_y}\n")
            
            if aresta_esta_a_direita_e_dentro_de_y:
                if (aresta.inicio.y > aresta.fim.y):
                    wn += 1
                elif (aresta.inicio.y < aresta.fim.y):
                    wn -= 1
        
        # for a in self._arestas():
        #     if a.inicio.y <= p.y:  # lê a primeira aresta criada
        #         if a.fim.y > p.y:  # Lê a ultima
        #             if a.esta_a_esquerda(p) > 0:
        #                 wn += 1  # Se está a esquerda ele coloca +1 no contador

        #     else:
        #         if a.fim.y <= p.y:
        #             if a.esta_a_esquerda(p) < 0:
        #                 wn -= 1  # Se está a direita ele coloca -1 no contador
        return wn


if __name__ == "__main__":
    poligono = Poligono(
        [
            [random.randint(20, 700), random.randint(20, 385)]
            for _ in range(10)
        ]
    )
    ponto = Ponto(x=random.randint(300, 400), y=random.randint(100, 305))

    print(f"Está dentro: {poligono.winding_number(ponto) != 0}: {poligono.winding_number(ponto)} pontos")
