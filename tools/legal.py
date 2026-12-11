"""Páginas legais da HALUGA: /privacidade e /exclusao-de-dados (exigidas pela Meta para o app de WhatsApp e Instagram).
Gerado por tools/gerar.py. Para atualizar o texto, edite aqui, mude VIGENCIA e rode python3 tools/gerar.py.
"""
import html
from dados import EMPRESA as E

esc = html.escape
VIGENCIA = "10 de dezembro de 2026"
END = f'{E["rua"]}, {E["bairro"]}, {E["cidade"]}/{E["uf"]}, CEP {E["cep"]}'
WA_LINK = f'https://wa.me/{E["whatsapp"]}'
CONTATO = (f'<a href="mailto:{E["email"]}">{E["email"]}</a> ou WhatsApp '
           f'<a href="{WA_LINK}" target="_blank" rel="noopener">{E["whatsapp_txt"]}</a>')

PRIVACIDADE = f"""
<p class="lead-doc">Esta política explica, de forma direta, quais dados pessoais a HALUGA coleta, para que usa, com quem compartilha e como você pode exercer seus direitos, conforme a Lei Geral de Proteção de Dados (LGPD, Lei nº 13.709/2018).</p>

<h2 id="quem-somos">1. Quem é o responsável pelos seus dados</h2>
<p>A controladora dos dados é a <strong>{esc(E["razao"])}</strong>, CNPJ {E["cnpj"]}, com sede na {esc(END)} (“HALUGA”, “nós”).</p>
<p><strong>Encarregado de dados (DPO) e canal de atendimento:</strong> {CONTATO}.</p>

<h2 id="dados">2. Quais dados coletamos</h2>
<ul>
<li><strong>Dados de cadastro e do pedido:</strong> nome, telefone/WhatsApp, e-mail, CPF ou CNPJ, endereço da obra e de cobrança, equipamentos pedidos, datas e período de locação.</li>
<li><strong>Conversas:</strong> mensagens de texto, áudios, fotos e arquivos que você envia pelo WhatsApp ou pelo Instagram da HALUGA, e as nossas respostas.</li>
<li><strong>Dados do contrato e financeiros:</strong> contrato de locação, assinatura eletrônica, notas fiscais, pagamentos e pendências.</li>
<li><strong>Dados de navegação no site:</strong> endereço IP, tipo de aparelho e navegador, páginas visitadas e cliques nos botões, registrados pelos nossos provedores de hospedagem e por ferramentas de medição.</li>
</ul>
<p>Não pedimos dados sensíveis (como saúde, religião ou biometria). Se você enviar algum por conta própria, usaremos só o necessário para atender ao seu pedido.</p>

<h2 id="finalidades">3. Para que usamos seus dados</h2>
<ul>
<li>Atender você e preparar o orçamento.</li>
<li>Fazer e cumprir o contrato de locação, inclusive a assinatura eletrônica.</li>
<li>Entregar e retirar os equipamentos no endereço da obra.</li>
<li>Cobrar, emitir nota fiscal e manter a contabilidade.</li>
<li>Enviar avisos sobre a sua locação, como o lembrete de devolução e a oferta de prorrogação.</li>
<li>Cumprir obrigações legais e regulatórias e nos defender em processos, se for preciso.</li>
<li>Manter o site funcionando, seguro e entender como ele é usado, para melhorá-lo.</li>
</ul>

<h2 id="assistente">4. Atendimento por assistente virtual</h2>
<p>As mensagens enviadas ao WhatsApp e ao Instagram da HALUGA podem ser respondidas, no primeiro momento, por uma <strong>assistente virtual com inteligência artificial</strong>. Ela coleta as informações do pedido (equipamento, endereço da obra e período) e passa para a nossa equipe, que confirma o orçamento.</p>
<ul>
<li>Você pode pedir <strong>atendimento humano a qualquer momento</strong>, é só escrever isso na conversa.</li>
<li>A assistente não fecha contrato nem aprova crédito sozinha: orçamentos, contratos e cobranças são conferidos pela equipe.</li>
<li>Você pode pedir a revisão, por uma pessoa, de qualquer decisão tomada apenas de forma automatizada (art. 20 da LGPD).</li>
</ul>

<h2 id="compartilhamento">5. Com quem compartilhamos</h2>
<p>Compartilhamos apenas o necessário para cada finalidade, com:</p>
<ul>
<li><strong>Meta</strong> (WhatsApp e Instagram): para receber e responder as suas mensagens.</li>
<li><strong>Provedores de nuvem e hospedagem</strong> (Amazon Web Services e Cloudflare): onde ficam o nosso sistema e o site.</li>
<li><strong>Provedor de inteligência artificial</strong> (Anthropic): para o funcionamento da assistente virtual.</li>
<li><strong>Assinatura eletrônica de contratos</strong> (ZapSign).</li>
<li><strong>Google</strong>: mapa da loja e fontes de texto exibidos no site e, quando ativadas, ferramentas de medição de acesso.</li>
<li><strong>Contabilidade</strong>, emissão de nota fiscal e meios de pagamento, para cumprir obrigações fiscais e receber.</li>
<li><strong>Autoridades públicas</strong>, quando a lei ou uma ordem judicial exigir.</li>
</ul>
<p><strong>Não vendemos seus dados.</strong> Alguns desses fornecedores guardam dados em servidores fora do Brasil. Nesses casos, a transferência segue o art. 33 da LGPD, com fornecedores que adotam cláusulas contratuais e medidas de proteção adequadas.</p>

<h2 id="bases-legais">6. Bases legais (por que podemos usar seus dados)</h2>
<ul>
<li><strong>Execução de contrato e procedimentos preliminares</strong> (art. 7º, V): orçamento, contrato, entrega, retirada e avisos da locação.</li>
<li><strong>Cumprimento de obrigação legal</strong> (art. 7º, II): nota fiscal, contabilidade e guarda de documentos.</li>
<li><strong>Exercício regular de direitos</strong> (art. 7º, VI): cobrança e defesa em processos.</li>
<li><strong>Legítimo interesse</strong> (art. 7º, IX): segurança, melhoria do atendimento e do site e contato sobre serviços parecidos com os que você já usou, sempre com opção de parar de receber.</li>
<li><strong>Consentimento</strong> (art. 7º, I): quando for o caso, como mensagens promocionais. Você pode retirar o consentimento a qualquer momento.</li>
</ul>

<h2 id="prazo">7. Por quanto tempo guardamos</h2>
<p>Guardamos os dados enquanto durar o atendimento ou a relação com você e, depois, pelos prazos exigidos em lei, como os da legislação tributária (em geral, 5 anos para documentos fiscais) e os prazos para exercício de direitos previstos no Código Civil. Passados os prazos, os dados são excluídos ou anonimizados.</p>

<h2 id="direitos">8. Seus direitos</h2>
<p>Pelo art. 18 da LGPD, você pode, a qualquer momento:</p>
<ul>
<li>confirmar se tratamos seus dados e ter acesso a eles;</li>
<li>corrigir dados incompletos, errados ou desatualizados;</li>
<li>pedir a anonimização, o bloqueio ou a eliminação de dados desnecessários, excessivos ou tratados em desacordo com a lei;</li>
<li>pedir a portabilidade dos dados para outro fornecedor;</li>
<li>pedir a eliminação dos dados tratados com o seu consentimento;</li>
<li>saber com quem compartilhamos seus dados;</li>
<li>saber o que acontece se não der o consentimento, e retirar o consentimento dado;</li>
<li>pedir a revisão de decisões automatizadas (art. 20).</li>
</ul>
<p><strong>Como pedir:</strong> envie a solicitação para {CONTATO}, informando seu nome e o telefone usado no atendimento. Podemos pedir uma confirmação de identidade para proteger você. Respondemos em até <strong>15 dias</strong>. Você também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD), em <a href="https://www.gov.br/anpd" target="_blank" rel="noopener">gov.br/anpd</a>.</p>
<p>Para excluir seus dados, veja também a página <a href="/exclusao-de-dados">Exclusão de dados</a>.</p>

<h2 id="seguranca">9. Segurança</h2>
<p>Usamos medidas técnicas e administrativas para proteger seus dados: conexão criptografada (HTTPS), acesso ao sistema só por pessoas autorizadas e com senha, e fornecedores com padrões reconhecidos de segurança. Nenhum sistema é 100% imune; se houver um incidente que possa trazer risco relevante, avisaremos você e a ANPD, como manda a lei.</p>

<h2 id="cookies">10. Cookies e armazenamento no navegador</h2>
<ul>
<li>O site guarda no seu próprio navegador a <strong>lista de orçamento</strong> que você monta, para ela não se perder. Ela não é enviada para nós até você mandar pelo WhatsApp.</li>
<li>O <strong>mapa do Google</strong> e as <strong>fontes de texto</strong> carregados no site podem gravar cookies e registrar o acesso, conforme as regras do Google.</li>
<li>Quando ativadas, ferramentas de medição (como o Google Analytics) usam cookies para contar visitas e cliques de forma estatística.</li>
</ul>
<p>Você pode apagar ou bloquear cookies nas configurações do seu navegador. O site continua funcionando, mas o mapa pode não aparecer.</p>

<h2 id="atualizacoes">11. Atualizações desta política</h2>
<p>Podemos atualizar esta política para refletir mudanças na lei ou nos nossos serviços. A versão em vigor fica sempre nesta página, com a data abaixo. Mudanças importantes serão avisadas no site.</p>
<p class="vig"><strong>Vigência:</strong> esta política vale a partir de {VIGENCIA}.</p>
"""

EXCLUSAO = f"""
<p class="lead-doc">Você pode pedir, a qualquer momento, que a HALUGA exclua os seus dados pessoais, inclusive os recebidos pelo WhatsApp e pelo Instagram. É simples e gratuito.</p>

<h2 id="como-pedir">Como pedir a exclusão</h2>
<ol class="passos">
<li><strong>Envie o pedido</strong> por e-mail para <a href="mailto:{E["email"]}?subject=Exclus%C3%A3o%20de%20dados">{E["email"]}</a> ou pelo WhatsApp <a href="{WA_LINK}?text=Quero%20pedir%20a%20exclus%C3%A3o%20dos%20meus%20dados." target="_blank" rel="noopener">{E["whatsapp_txt"]}</a>.</li>
<li><strong>Informe</strong> seu nome completo e o telefone (ou o perfil do Instagram) que você usou para falar com a gente.</li>
<li><strong>Aguarde a confirmação.</strong> Respondemos em até <strong>15 dias</strong>, contando o que foi excluído.</li>
</ol>
<p>Para proteger você, podemos pedir uma confirmação de que o pedido é seu antes de excluir.</p>

<h2 id="o-que-e-excluido">O que é excluído</h2>
<ul>
<li>Cadastro e contatos (nome, telefone, e-mail e endereços).</li>
<li>Conversas e áudios do WhatsApp e do Instagram guardados no nosso sistema.</li>
<li>Orçamentos que não viraram locação.</li>
</ul>

<h2 id="o-que-fica">O que pode ficar guardado por obrigação legal</h2>
<p>Alguns dados precisam ser mantidos pelo prazo que a lei exige, mesmo depois do pedido, como <strong>notas fiscais</strong>, <strong>contratos de locação</strong> e registros de pagamento (em geral, 5 anos para documentos fiscais). Eles ficam guardados com acesso restrito, só para essa finalidade, e são excluídos ao fim do prazo.</p>
<p>Se você tiver uma locação em andamento ou valores em aberto, os dados ligados a ela são mantidos até a conclusão.</p>

<h2 id="meta">Dados no WhatsApp e no Instagram</h2>
<p>Excluímos as conversas do nosso sistema. As mensagens que ficam no seu próprio aparelho e nas contas da Meta seguem as regras do WhatsApp e do Instagram; você pode apagá-las direto no aplicativo.</p>

<p>Mais detalhes na nossa <a href="/privacidade">Política de Privacidade</a>.</p>
"""
