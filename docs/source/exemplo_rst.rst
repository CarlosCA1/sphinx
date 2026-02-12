==============================
Introdución a restructure text
==============================

-----------------------------------------
Breve introdución á escritura de docs rst
-----------------------------------------

Título
======

Subtítulo
---------

Titulo de sección
~~~~~~~~~~~~~~~~~
Outro máis
++++++++++
Parágrafos
************

Texto plano sen ningunha marca considérase un parágrafo.

Enfatizando o texto
*******************
En calquera texto necesitamos **remarcar** o  contido. Para chamar a atención dentro dun texto utilízase a *cursiva*, que remarca a palabra dentro do texto.
Tamén se usan as ``comillas`` para mostrar exemplos de código.

Como escribir os asteriscos e comiñas.
::::::::::::::::::::::::::::::::::::::
Para o uso de \ * \ hai que utilizar as barras de escape '\\'. Pasa o mesmo coas comiñas \ ` \, que se poden mostrar coa barra de escape.

Bloques de código
*******************************

* Esta é unha lista ordenada
* Ten dous elementos. Este elemento pode
  ocupar dúas liñas.

  * Unha sublista dentro da lista.
  * Sangra os elementos.

1. Primeiro elemento dunha lista ordenada
2. Segundo elemento.

Outra lista ordenada

#. Esta tamén é ordenada
#. Vaise numerando automáticamente.

   #. Segue coa numeración anterior.
   #. E fai unha sublista.

Termos
  Definición do termo, que ten que estar sangrado.

  Pode ter varios parágrafos.

Outro termo
  Podemos escribir tantos como precisemos.

| Podemos definir bloques de texto
| Para iso usamos o caracter \ |
| que nos axuda a enfatizar o texto.

Temos a introdución aos bloques, como parágrafo. O que segue é un bloque de código::

  Este é o bloque espacial
  onde podo escribir o meu
  código

language = 'es'

Este xa é un texto normal

Táboas
******

+-----------------------+----------------+--------------+-----------+
|Cabeceira liña col. 1  | Cab 2          | Cab 3        | Cab 4     |
|(Cabeceira é opcional) |                |              |           |
+=======================+================+==============+===========+
|Elemento fila 1, col 1 | col 2          | col 3        | col 4     |
+-----------------------+----------------+--------------+-----------+
|Elemento fila 2, col 1 | col 2          | col 3        | col 4     |
+-----------------------+----------------+--------------+-----------+

Ou con iguais sen liñas e +. = só en incio, final e separación de cabeceira

Ligazóns
*******

Este texto pode ter unha ligazón a `Sphinx`_.

.. _Sphinx: https://www.sphinx-doc.org

Pódense definir `ligazóns <https://www.sphinx-doc.org/>`_ inline.

Directivas
**********

.. attention::

   O texto que queremos incluír no bloque!

.. caution::

   Coidado!

.. danger::

   Be careful!

.. error::

   Trabucaches!

.. important::

   Teno en conta

.. warning::

   Precaución

.. note::

   Información

.. code-block::
   :caption: Un exemplo

    Esta liña precisa catro espazos

.. image:: _static/equis23x23.jpg

ESte texto ten notas [#f1]_ para despois aclaralas no remate [#f2]_ do documento.

Outros parágrafos en medio.


.. rubric:: Notas ao pé:

.. [#f1] Son aclaracións sobre o que se está a describir.
.. [#f2] Adoitan poñerse á fin do texto.