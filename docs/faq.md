# ❓ FAQ

> ⬅️ [README principal](../README.md)

**A porta 9201 está ocupada.** Abra o `.env` e troque `PORTA_JUPYTER` por outra (ex.: 9202). Depois `make subir`.

**O JupyterLab não abre.** Rode `make status`. Se o container não estiver "healthy", `make consertar`.

**A conferência reprova mesmo depois de eu rodar o notebook.** Confira primeiro se você preencheu a célula «✋ Sua vez» do notebook. Se preencheu, leia a pista: a sua conclusão não bateu com o efeito plantado, com tolerância. Rode o notebook inteiro (Kernel → Restart and Run All) e confira de novo.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**Perdi o meu progresso?** Não. O placar vem das conclusões em `saida/respostas.json` (fora do git). `make derruba` e `make limpar` mantêm os notebooks.

**Mudou o número entre duas máquinas?** Não deveria: os dados são determinísticos (mesma semente, data de referência fixa). Se mudou, confira a versão da imagem (`make limpar` e `make subir`).

**Quero recomeçar a trilha.** `make recomecar` apaga as suas conclusões.
