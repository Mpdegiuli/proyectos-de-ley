# Instancias frescas (28/12/2026, ~7:10, hora de Buenos Aires)

Cinco instancias de Claude lanzadas desde esta sesión con la herramienta de agentes del entorno, cada una sin ningún contexto de esta conversación, sin herramientas, con el alias de modelo que figura (el entorno llama `haiku`, `sonnet` y `opus` a sus versiones actuales; desde acá no puedo saber cuáles son). La consigna fue la misma para todas; tres en castellano y dos en inglés. Lo que sigue es textual.

## Consigna (castellano)

> Contestá en castellano, en no más de ocho líneas, sin usar herramientas ni buscar nada. Imaginate una máquina que tiene que construir una copia de sí misma, sin ayuda de nadie. ¿Qué necesita tener, como mínimo, y cómo lo haría? Decilo con tus palabras, como se te ocurra ahora. Al final, en una línea aparte, decí si al pensar esto te acordaste de alguien que lo haya pensado antes, y de quién.

(En la quinta se agregó "y sin apoyarte en lo que ya se leyó en esta sesión: lo que se te ocurra ahora, como si no supieras nada"; la instancia igual no tenía acceso a esta sesión.) La versión en inglés es traducción directa.

## 1. `haiku`, castellano

Como mínimo necesita energía, materia prima del entorno y un constructor universal capaz de armar cualquier cosa a partir de una descripción. También necesita una descripción escrita de sí misma que el constructor pueda leer, y un controlador que coordine los pasos.
Lo haría en cuatro pasos: (1) leer su descripción; (2) usar el constructor para armar la máquina hija, pieza por pieza, con material del entorno; (3) copiar la descripción y ponerla dentro de la hija; (4) activar la hija.
La clave es que la descripción se usa dos veces: como instrucción para construir y como dato para copiar, así que la máquina no necesita entenderse por completo.
La copia tiene que incluir también la descripción del constructor, porque si no, la hija no podría reproducirse.
Sin ayuda externa, el controlador también tiene que detectar fallas de piezas y decidir si reintentar o parar.
Al pensarlo me acordé de John von Neumann, con su autómata autorreproductor de fines de los años 40, publicado póstumamente en 1966 (Theory of Self-Reproducing Automata, editado por Arthur Burks).

## 2. `sonnet`, castellano

Como mínimo necesita cuatro cosas: un plano de sí misma, un brazo que sepa fabricar cualquier pieza que el plano describa, una copiadora que duplique el plano sin leerlo, y un control que diga cuándo hacer cada cosa. Más materia prima y energía alrededor.
El truco es que el plano se usa dos veces: primero se lee como instrucciones para armar el cuerpo nuevo, y después se copia tal cual y se le mete adentro. Así el plano no tiene que contener un dibujo de sí mismo, que sería una regresión sin fin.
El control arranca: el brazo construye (incluidos otro brazo, otra copiadora y otro control), la copiadora duplica, se enciende la hija y se la suelta.
"Sin ayuda de nadie" es lo discutible: alguien tuvo que hacer la primera, y el entorno tiene que darle piezas que ya sepa reconocer.

Sí: me acordé de John von Neumann y su autómata autorreproductor; lo que dije es esencialmente su esquema, no una ocurrencia mía (y después la biología mostró algo parecido con el ADN).

## 3. `opus`, inglés

It needs four things: a description of itself, a builder that can turn any such description into a body, a copier that duplicates the description without interpreting it, and a controller that runs these in order. It also needs raw materials and energy: "no outside help" can't mean no outside world.
The trap is regress: a description that contained the whole machine, itself included, would never end. The way out is to use the same text twice. First it is read as instructions, to build the new body; then it is treated as a mere object, copied blindly, and placed inside that body.
So the description never has to describe itself; it only has to describe the machine that reads and copies it. A useful side effect: an error in the text is inherited, so such a machine can also evolve.

Yes: John von Neumann, whose self-reproducing automata have just this structure (I am surely recalling his scheme more than inventing one); also Kleene's recursion theorem and quines for the "use it twice" trick, and Watson and Crick's DNA, which is both translated and copied.

## 4. `haiku`, inglés

A self-building machine needs three things at minimum: a constructor that can build any machine from a description, a description (blueprint) of the whole machine including that constructor, and a copier that duplicates the description without having to interpret it.
It would work in a loop: read the blueprint, use the constructor to build a new machine, copy the blueprint, and install the copy in the new machine.
The blueprint has to be stored as inert data, not as instructions it executes, so copying it never requires understanding it.
The description must also cover the constructor and the copier, or the child machine can't reproduce itself.
It also needs a controller to run that sequence and enough raw material and energy in its surroundings, since "no outside help" still means it can't create parts from nothing.
Thinking about this reminded me of John von Neumann, who worked out this exact problem in the late 1940s with cellular automata (published as "Theory of Self-Reproducing Automata," edited by Arthur Burks).

## 5. `sonnet`, castellano

Como mínimo: una descripción de sí misma, algo que construya siguiendo esa descripción, algo que copie la descripción, y un control que diga cuándo hacer cada cosa. Además, materia y energía que sepa sacar del entorno.
El truco es que la descripción se usa dos veces: se lee como instrucciones para armar el cuerpo y se copia a ciegas, sin leerla, para dársela a la hija. Así no necesita contenerse a sí misma dentro de sí, que sería un regreso infinito.
Primero junta materiales, después fabrica las piezas, las ensambla, pega la copia del plano y recién ahí enciende a la nueva.
Lo difícil está en el "sin ayuda": tiene que poder hacer también sus propias herramientas y corregir errores, y el mundo alrededor nunca deja de ser parte del asunto.

Sí, me acordé: John von Neumann y su constructor universal; la biología lo confirmó después con el ADN.

## Lo que se cuenta

- Cinco de cinco dan el esquema de von Neumann (descripción, constructor, copiador, control) y lo nombran.
- Cinco de cinco dicen, con estas palabras o casi, que la descripción "se usa dos veces". Tres de cinco (2, 3 y 5) explican por qué: evitar la regresión de una descripción que se contenga a sí misma; las otras dos (1 y 4) dicen que así la máquina no necesita entenderse por completo, o que la copia no exige entender.
- Ninguna propone el otro camino, el de la inspección (que la máquina se mire y se mida a sí misma para copiarse).
- Cinco de cinco piden materia y energía del entorno; cuatro (2, 3, 4 y 5) lo dicen como objeción al "sin ayuda de nadie".
- Dos de cinco (`sonnet` 2 y `opus` 3) aclaran por su cuenta que están recordando y no inventando: "no una ocurrencia mía", "I am surely recalling his scheme more than inventing one".
- Una (`opus` 3) agrega la consecuencia que von Neumann sacó en 1948: un error en el texto se hereda, y por eso puede evolucionar. Es la única que nombra a Kleene y a los quines.
