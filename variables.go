// Analogía: Almacén de Amazon

// Supongamos que trabajamos en un centro logístico de Amazon.

// Hay un monitor que indica:

// PedidosPendientes = 72
// Cada vez que un repartidor sale con un paquete:

// PedidosPendientes = 71

// Después:

// PedidosPendientes = 70

// Y al terminar el turno:

// PedidosPendientes = 9

// La pantalla es la variable.

// El número mostrado es el valor.

// El nombre PedidosPendientes nunca cambia.

// Lo único que cambia es el número.

// 4. Analogía: Pokémon (Generaciones 1 y 2)

// Supongamos que tienes un Pikachu.

// PikachuHP = 100

// Empieza una batalla.

// Un Geodude usa Terremoto.

// Ahora:

// PikachuHP = 52

// Después usas una Poción.

// PikachuHP = 72

// El nombre sigue siendo:

// PikachuHP

// Lo que cambia es la cantidad de vida.

// Otro ejemplo:

// Pokeballs = 15

// Capturas un Zubat.

// Pokeballs = 14

// Compras más.

// Pokeballs = 34

// La variable representa algo que cambia durante el juego.

package main

import "fmt"

func main() {
	numeroPedidos := 72

	numeroPedidos = 9

	fmt.Println(numeroPedidos)
}
