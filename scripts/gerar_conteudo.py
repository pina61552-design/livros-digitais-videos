import json
CTA = ("Envia mensagem\nà página", "Envia-nos mensagem agora e recebe o pacote completo.")
PRECO = ("115 livros\npor 1000 Kz", "São cento e quinze livros por apenas mil kwanzas.")
V = [
 ("115 LIVROS\npor 1000 Kz","Cento e quinze livros digitais por mil kwanzas.","Romance, mistério,\nfinanças e mais","Romance, mistério, finanças e muito mais no teu telemóvel."),
 ("Quanto custa\num livro?","Quanto custa um livro hoje?","Aqui são menos de\n10 Kz cada","Aqui, cada livro sai por menos de dez kwanzas."),
 ("Sem estante,\nsem peso","Uma biblioteca inteira sem ocupar espaço em casa.","Lê no telemóvel\nonde quiseres","Lê no telemóvel, no autocarro ou em casa."),
 ("Gostas de\nromance?","Gostas de romance?","Histórias de amor\npara suspirar","Temos histórias de amor para suspirar."),
 ("Fã de\nmistério?","És fã de mistério?","Segredos até\nà última página","Segredos e reviravoltas até à última página."),
 ("Queres\naventura?","Queres aventura?","Viaja sem sair\nde casa","Viaja pelo mundo sem sair de casa."),
 ("Aprende a gerir\no teu dinheiro","Queres aprender a gerir o teu dinheiro?","Livros de finanças\npara começar já","Livros de finanças para começares hoje."),
 ("Queres mudar\nde vida?","Queres mudar de vida?","Desenvolvimento\npessoal para crescer","Livros de desenvolvimento pessoal para cresceres."),
 ("És estudante?","És estudante?","Lê mais,\naprende mais","Quem lê mais, aprende mais."),
 ("Só 5 minutos\npor dia","Só cinco minutos de leitura por dia.","Mudam a tua\nsemana","Cinco minutos por dia mudam a tua semana."),
 ("Prenda\nbarata?","Procuras uma prenda barata?","Oferece uma\nbiblioteca inteira","Oferece uma biblioteca inteira a alguém especial."),
 ("Sem tempo\npara ler?","Achas que não tens tempo para ler?","Lê em pequenos\nmomentos","Lê em pequenos momentos do teu dia."),
 ("Redes sociais\no dia todo?","Passas o dia nas redes sociais?","Troca uma hora\npor leitura","Troca uma hora de redes por uma hora de leitura."),
 ("Quantos livros\nleste este ano?","Quantos livros leste este ano?","Ainda dá tempo\nde ler mais","Ainda vais a tempo de ler muito mais."),
 ("Meta para 2027:\nler mais","A tua meta para dois mil e vinte e sete é ler mais?","Começa já com\n115 livros","Começa já com cento e quinze livros."),
 ("Férias e Natal\nà porta","As festas estão aí.","Aproveita para\nler à vontade","Aproveita para ler à vontade."),
 ("1 livro\nou 115?","Comprar um livro ou cento e quinze?","Pacote completo\npor 1000 Kz","O pacote completo custa só mil kwanzas."),
 ("Como\nreceber?","Como recebes os livros?","Escreve-nos e\ncombinamos tudo","Escreve-nos e combinamos o pagamento e a entrega."),
 ("Menos que\num lanche","Custa menos que um lanche.","Mas dura\nmuito mais","Mas dura muito mais tempo."),
 ("Dúvidas\nsobre o pacote?","Tens dúvidas sobre o pacote?","Pergunta-nos\nsem compromisso","Pergunta-nos sem compromisso."),
 ("Lembrete\nda semana","Lembrete da semana.","115 livros\nno teu telemóvel","Cento e quinze livros no teu telemóvel por mil kwanzas."),
]
tags = ["#livrosdigitais #ebooks #leitura #angola #livros", "#livros #lerlivros #romance #misterio #aventura",
        "#financas #desenvolvimentopessoal #livrosdigitais #angola #crescer"]
rot = []
for i,(h,hf,b,bf) in enumerate(V,1):
    rot.append({"id":f"v{i:02d}","hashtags":tags[i%3],
      "legenda":f"{h.replace(chr(10),' ')} {b.replace(chr(10),' ')}. Pacote com 115 livros por 1000 Kz.",
      "cenas":[{"texto":h,"fala":hf},{"texto":b,"fala":bf},{"texto":PRECO[0],"fala":PRECO[1]},{"texto":CTA[0],"fala":CTA[1]}]})
json.dump(rot, open("scripts/roteiros.json","w"), ensure_ascii=False, indent=1)

P = [
 "Qual é o teu género favorito? Romance, mistério, aventura, finanças ou desenvolvimento pessoal? Diz-nos nos comentários! 👇",
 "Um bom livro faz companhia em qualquer lugar. Temos 115 digitais num só pacote por 1000 Kz. 📚",
 "Ler 10 páginas por dia dá mais de 3 mil páginas num ano. Começa hoje com o nosso pacote de livros digitais.",
 "Dica do dia: escolhe um horário fixo para ler, nem que sejam 10 minutos. O hábito vem com a repetição. 📖",
 "Cada livro do nosso pacote sai por menos de 10 Kz. Pacote completo: 115 livros por 1000 Kz.",
 "Perguntamos: preferes ler no telemóvel ou em papel? Conta-nos nos comentários. 😊",
 "Livros de finanças ajudam a organizar o dinheiro, planear gastos e criar o hábito de poupar. Estão no pacote! 💰",
 "Desenvolvimento pessoal é treinar a mente todos os dias. Temos livros para isso no pacote completo.",
 "Mistério ou romance? Escolhe uma história para esta noite e deixa o telemóvel só para ler. 🌙",
 "Prenda de Natal diferente: uma biblioteca digital com 115 livros por 1000 Kz. 🎁",
 "Hoje não precisas de estante: 115 livros no teu telemóvel por apenas 1000 Kz.",
 "Quem lê, aprende mais e fala melhor. Convida um amigo que gosta de ler e partilha esta página! 🤝",
 "Quantos livros queres ler em 2027? Comenta o teu número e começa já. 🎯",
 "Aventura para fugir da rotina: abre um livro e viaja sem sair de casa. ✈️",
 "Pacote completo: romance, aventura, mistério, desenvolvimento pessoal, finanças e outros. Tudo por 1000 Kz.",
 "Dúvidas sobre o pacote? Envia mensagem à página e respondemos com gosto.",
 "Estudante? Ler mais melhora a escrita, o vocabulário e a concentração. Começa com o nosso pacote.",
 "Um livro por semana são 52 por ano. Com 115 tens leitura para mais de dois anos! 📚",
 "Gostas desta página? Partilha com quem ama ler e ajuda-nos a chegar a mais pessoas. 🙏",
 "Menos redes sociais, mais livros. Troca uma hora por leitura hoje.",
 "Ler antes de dormir ajuda a relaxar. Que livro vais ler esta noite? 🌙",
 "Livros digitais não ocupam espaço, não se estragam e estão sempre contigo.",
 "Qual foi o último livro que leste e recomendas? Partilha nos comentários! 💬",
 "Oferta que não pesa no bolso: 115 livros por 1000 Kz. Envia mensagem à página.",
 "Ler é um investimento barato com retorno para a vida toda. Começa com 1000 Kz.",
 "Fim de semana é tempo de leitura. Escolhe o teu género favorito e mergulha! 🏖️",
 "Temos livros para todos os gostos e idades. Pergunta-nos o que procuras!",
 "Obrigado a quem nos acompanha! Esta semana tivemos muitas histórias novas. Continua connosco. ❤️",
]
H = " #livrosdigitais #leitura #angola"
posts = [{"id":f"p{i+1:02d}","texto":t+H,"foto": (i%2==1)} for i,t in enumerate(P)]
json.dump(posts, open("scripts/posts.json","w"), ensure_ascii=False, indent=1)
print(len(rot), len(posts))
