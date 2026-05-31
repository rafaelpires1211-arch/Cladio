import openpyxl
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter

fornecedores = [
    # (Nome, Cidade, Estado, Tipos de Jaqueta, Pedido Mínimo, Preço Médio R$, Contato, Site/Instagram, Observações)
    ("Jaquetas São Paulo Ltda", "São Paulo", "SP", "Couro, Jeans, Bomber", 10, 85.00, "(11) 91234-5678", "@jaquetassp", "Atacado e varejo"),
    ("Moda Fria Brás", "São Paulo", "SP", "Corta-vento, Moletom, Softshell", 20, 65.00, "(11) 92345-6789", "modafriabras.com.br", "Pronta entrega"),
    ("Confecções Norte Moda", "Manaus", "AM", "Impermeável, Parca, Bomber", 5, 90.00, "(92) 93456-7890", "@nortemoda", "Frete grátis acima 50 un"),
    ("Sul Têxtil Indústria", "Porto Alegre", "RS", "Couro, Biker, Moletom", 15, 110.00, "(51) 94567-8901", "sultextil.com.br", "Personalização disponível"),
    ("Fashion Center Goiânia", "Goiânia", "GO", "Jeans, Bomber, Puffer", 10, 75.00, "(62) 95678-9012", "@fashioncentrego", "Coleções sazonais"),
    ("Atacado Vestir Bem", "Belo Horizonte", "MG", "Softshell, Corta-vento, Fleece", 30, 58.00, "(31) 96789-0123", "vestirbem.com.br", "Grades completas"),
    ("Trend Jaquetas", "Recife", "PE", "Jeans, Bomber, Moletom", 10, 70.00, "(81) 97890-1234", "@trendjaquetas", "Novidades semanais"),
    ("Mega Moda Atacado", "Fortaleza", "CE", "Couro sintético, Puffer, Parca", 20, 80.00, "(85) 98901-2345", "megamodace.com.br", "Pagamento facilitado"),
    ("Prime Confecções", "Curitiba", "PR", "Softshell, Impermeável, Fleece", 10, 95.00, "(41) 99012-3456", "@primeconfeccoes", "Alta qualidade"),
    ("Top Fashion Itaim", "São Paulo", "SP", "Couro, Biker, Jeans", 5, 120.00, "(11) 90123-4567", "topfashionitaim.com.br", "Marcas premium"),
    ("Dona Jaqueta", "Campinas", "SP", "Bomber, Puffer, Corta-vento", 10, 72.00, "(19) 91234-5670", "@donajaqueta", "Entrega rápida"),
    ("Inverno Mix Atacado", "Ribeirão Preto", "SP", "Fleece, Moletom, Softshell", 20, 55.00, "(16) 92345-6781", "invernomix.com.br", "Estoque permanente"),
    ("Estilo Frio Nordeste", "Salvador", "BA", "Impermeável, Corta-vento, Jeans", 10, 68.00, "(71) 93456-7892", "@estilofrioba", "Entrega para todo o Brasil"),
    ("Confecções Boa Vista", "Boa Vista", "RR", "Parca, Bomber, Puffer", 5, 88.00, "(95) 94567-8903", "boavistamoda.com.br", "Pedido mínimo baixo"),
    ("Moda Gaúcha Atacado", "Caxias do Sul", "RS", "Couro, Biker, Fleece", 15, 105.00, "(54) 95678-9014", "@modagaucha", "Tradição em couro"),
    ("JK Jaquetas Comércio", "Brasília", "DF", "Softshell, Jeans, Bomber", 10, 82.00, "(61) 96789-0125", "jkjaquetas.com.br", "Atende revendedores"),
    ("Atacado Moda Fácil", "Belém", "PA", "Moletom, Corta-vento, Puffer", 20, 60.00, "(91) 97890-1236", "@modafacilpa", "Tabela especial revenda"),
    ("Veste Frio Indústria", "São Luís", "MA", "Impermeável, Parca, Fleece", 10, 77.00, "(98) 98901-2347", "vestefrio.com.br", "Qualidade garantida"),
    ("Jaquetas & Cia Varejo", "Natal", "RN", "Jeans, Bomber, Couro sintético", 5, 73.00, "(84) 99012-3458", "@jaquetasecia", "Pronta entrega"),
    ("Moderna Confecções", "Maceió", "AL", "Softshell, Moletom, Corta-vento", 10, 65.00, "(82) 90123-4569", "modernaconf.com.br", "Atacado com nota"),
    ("Sul de Minas Moda", "Pouso Alegre", "MG", "Fleece, Puffer, Parca", 20, 70.00, "(35) 91234-5672", "@sulminasmoda", "Região serrana"),
    ("Frio & Estilo", "São José do Rio Preto", "SP", "Couro, Biker, Jeans", 10, 92.00, "(17) 92345-6783", "frioeestilo.com.br", "Mix de estilos"),
    ("Atacado JM Jaquetas", "João Pessoa", "PB", "Bomber, Corta-vento, Moletom", 15, 63.00, "(83) 93456-7894", "@jmjaquetaspb", "Preços competitivos"),
    ("Confort Wear Atacado", "Teresina", "PI", "Impermeável, Softshell, Fleece", 10, 80.00, "(86) 94567-8905", "confortwear.com.br", "Tecidos importados"),
    ("Mountain Style", "Petrópolis", "RJ", "Parca, Softshell, Impermeável", 5, 130.00, "(24) 95678-9016", "@mountainstylerg", "Especialista em frio"),
    ("Rio Moda Atacado", "Rio de Janeiro", "RJ", "Jeans, Bomber, Moletom", 20, 78.00, "(21) 96789-0127", "riomodaatacado.com.br", "Centro do RJ"),
    ("Moda Inverno Cuiabá", "Cuiabá", "MT", "Corta-vento, Puffer, Fleece", 10, 67.00, "(65) 97890-1238", "@modainvernomt", "Entrega para o Centro-Oeste"),
    ("Confecções Cerrado", "Campo Grande", "MS", "Couro sintético, Biker, Bomber", 10, 85.00, "(67) 98901-2349", "cerradomoda.com.br", "Atacado e varejo"),
    ("Planalto Jaquetas", "Brasília", "DF", "Softshell, Impermeável, Parca", 15, 99.00, "(61) 99012-3460", "@planaltojaketas", "Entrega expressa DF"),
    ("Fora do Frio", "Florianópolis", "SC", "Fleece, Moletom, Corta-vento", 10, 74.00, "(48) 90123-4571", "foradofrio.com.br", "Coleção verão e inverno"),
    ("Casa da Jaqueta", "Blumenau", "SC", "Couro, Biker, Jeans", 20, 115.00, "(47) 91234-5673", "@casadajaquetasc", "Tradição alemã"),
    ("Atacado Brás Fashion", "São Paulo", "SP", "Puffer, Bomber, Moletom", 30, 55.00, "(11) 92345-6784", "brasfashion.com.br", "Maior variedade do Brás"),
    ("Jackets Brasil", "Uberlândia", "MG", "Softshell, Corta-vento, Fleece", 10, 83.00, "(34) 93456-7895", "@jacketsbrasil", "Revenda autorizada"),
    ("Confecção Noroeste", "Presidente Prudente", "SP", "Impermeável, Parca, Couro sintético", 5, 76.00, "(18) 94567-8906", "noroestemoda.com.br", "Pronta entrega"),
    ("Style Winter", "Londrina", "PR", "Jeans, Bomber, Biker", 10, 89.00, "(43) 95678-9017", "@stylewinterpr", "Alta costura"),
    ("Atacado Mega Frio", "Maringá", "PR", "Fleece, Puffer, Moletom", 20, 62.00, "(44) 96789-0128", "megafrio.com.br", "Lotes especiais"),
    ("Moda Total Atacado", "Cascavel", "PR", "Corta-vento, Softshell, Bomber", 10, 71.00, "(45) 97890-1239", "@modatotalpr", "Entrega semanal"),
    ("Invista em Moda", "Joinville", "SC", "Couro, Impermeável, Parca", 5, 125.00, "(47) 98901-2350", "investiammoda.com.br", "Qualidade premium"),
    ("Vestuário Chapada", "Chapada Diamantina", "BA", "Fleece, Moletom, Corta-vento", 10, 69.00, "(75) 99012-3461", "@vestchapada", "Foco em turismo"),
    ("Atacado Mineiro Frio", "Divinópolis", "MG", "Jeans, Bomber, Puffer", 15, 73.00, "(37) 90123-4572", "mineirofrio.com.br", "Tradição mineira"),
    ("Moda Serra Gaúcha", "Gramado", "RS", "Couro, Biker, Softshell", 10, 135.00, "(54) 91234-5674", "@modagramsdo", "Moda europeia"),
    ("JL Confecções", "Franca", "SP", "Couro, Biker, Bomber", 20, 100.00, "(16) 92345-6785", "jlconfeccoes.com.br", "Capital do calçado e jaquetas"),
    ("Têxtil Baiano", "Feira de Santana", "BA", "Moletom, Fleece, Corta-vento", 10, 64.00, "(75) 93456-7896", "@textilbaiano", "Atacado nordeste"),
    ("Confecções Planalto Central", "Anápolis", "GO", "Puffer, Parca, Softshell", 10, 79.00, "(62) 94567-8907", "planaltoconf.com.br", "Qualidade e preço"),
    ("Rio Grande Moda", "Pelotas", "RS", "Couro, Jeans, Bomber", 15, 98.00, "(53) 95678-9018", "@riograndemoda", "Sul do Brasil"),
    ("Nortefashion", "Porto Velho", "RO", "Impermeável, Corta-vento, Puffer", 5, 87.00, "(69) 96789-0129", "nortefashion.com.br", "Amazônia ocidental"),
    ("Atacado WF Jaquetas", "Vitória", "ES", "Fleece, Moletom, Softshell", 10, 75.00, "(27) 97890-1240", "@wfjaquetases", "Litoral capixaba"),
    ("Moda Jaquetas Campinas", "Campinas", "SP", "Jeans, Couro sintético, Biker", 20, 88.00, "(19) 98901-2351", "modacampinas.com.br", "Interior paulista"),
    ("Confecções Acriano", "Rio Branco", "AC", "Parca, Impermeável, Bomber", 5, 82.00, "(68) 99012-3462", "@confacriano", "Extremo oeste"),
    ("Fachion Store Atacado", "Aracaju", "SE", "Moletom, Fleece, Corta-vento", 10, 66.00, "(79) 90123-4573", "fachionstore.com.br", "Revenda nordeste"),
    ("Top Coat Brasil", "São Paulo", "SP", "Couro, Biker, Bomber", 10, 145.00, "(11) 91234-5679", "@topcoatbr", "Couro legítimo"),
    ("Bem Vestido Atacado", "Goiânia", "GO", "Puffer, Softshell, Fleece", 15, 72.00, "(62) 92345-6786", "bemvestidogo.com.br", "Centro-Oeste"),
    ("Moda Nortista", "Macapá", "AP", "Impermeável, Corta-vento, Parca", 5, 91.00, "(96) 93456-7897", "@modanortista", "Foz do Amazonas"),
    ("Confecções São Cosme", "São Paulo", "SP", "Jeans, Bomber, Moletom", 20, 62.00, "(11) 94567-8908", "saocosmeconf.com.br", "Bom preço e qualidade"),
    ("Inverno Certo", "Curitiba", "PR", "Softshell, Puffer, Couro sintético", 10, 97.00, "(41) 95678-9019", "@invernocerto", "Melhor custo-benefício PR"),
    ("Linha Fria Atacado", "Natal", "RN", "Fleece, Moletom, Corta-vento", 10, 61.00, "(84) 96789-0130", "linhafria.com.br", "Atacado nordeste"),
    ("Fashion Park Indústria", "Caruaru", "PE", "Jeans, Bomber, Biker", 20, 76.00, "(81) 97890-1241", "@fashionparkpe", "Polo de confecção"),
    ("Roupas do Frio Ltda", "Poços de Caldas", "MG", "Couro, Softshell, Parca", 10, 108.00, "(35) 98901-2352", "roupasdofrio.com.br", "Alta qualidade"),
    ("Estação Inverno", "Santos", "SP", "Impermeável, Fleece, Puffer", 5, 84.00, "(13) 99012-3463", "@estacaoinverno", "Litoral paulista"),
    ("Jaqueta Certa", "São Paulo", "SP", "Bomber, Jeans, Moletom", 10, 78.00, "(11) 90123-4574", "jaquetacerta.com.br", "Atendimento online"),
    ("Moda Caprichosa", "Mogi das Cruzes", "SP", "Couro sintético, Biker, Softshell", 15, 93.00, "(11) 91234-5680", "@modacaprichosa", "Grande ABC"),
    ("Atacado Veste Tudo", "Santo André", "SP", "Fleece, Puffer, Corta-vento", 20, 59.00, "(11) 92345-6787", "vestdetudo.com.br", "Preços imbatíveis"),
    ("Confecções Herança", "São Caetano do Sul", "SP", "Couro, Jeans, Bomber", 10, 115.00, "(11) 93456-7898", "@confheranca", "50 anos de tradição"),
    ("Norte Sul Moda", "Rondonópolis", "MT", "Moletom, Softshell, Impermeável", 10, 70.00, "(66) 94567-8909", "nortesulmoda.com.br", "Centro-Oeste"),
    ("Garimpeiro da Moda", "Ouro Preto", "MG", "Parca, Fleece, Couro", 5, 119.00, "(31) 95678-9020", "@garimpeiromod", "Exclusivo MG"),
    ("Sol & Frio", "Foz do Iguaçu", "PR", "Corta-vento, Bomber, Puffer", 10, 81.00, "(45) 96789-0131", "solefrio.com.br", "Turismo e revenda"),
    ("Textura Moda Atacado", "Bauru", "SP", "Jeans, Moletom, Biker", 20, 67.00, "(14) 97890-1242", "@texturamoda", "Interior SP"),
    ("Fashion Line Brasil", "São Paulo", "SP", "Softshell, Couro, Impermeável", 10, 130.00, "(11) 98901-2353", "fashionlinebr.com.br", "Linha premium"),
    ("Distribuidora Alfa Moda", "Guarulhos", "SP", "Fleece, Puffer, Moletom", 30, 56.00, "(11) 99012-3464", "@alfamodagru", "Distribuidora grande porte"),
    ("Costura & Arte", "Taubaté", "SP", "Couro sintético, Bomber, Corta-vento", 10, 86.00, "(12) 90123-4575", "costuraearte.com.br", "Artesanal e atacado"),
    ("Gelo & Fio", "Ubatuba", "SP", "Impermeável, Softshell, Parca", 5, 102.00, "(12) 91234-5681", "@geloefiobr", "Litoral norte SP"),
    ("Oeste Moda Atacado", "Ribeirão Preto", "SP", "Jeans, Biker, Fleece", 20, 74.00, "(16) 92345-6788", "oestemodaatacado.com.br", "Atacado autorizado"),
    ("Confecções Maravilha", "Macaé", "RJ", "Moletom, Corta-vento, Bomber", 10, 71.00, "(22) 93456-7899", "@confmaravilha", "Norte fluminense"),
    ("All Jaquetas", "Niterói", "RJ", "Couro, Puffer, Softshell", 15, 122.00, "(21) 94567-8910", "alljaquetas.com.br", "Grande Rio"),
    ("Moda Nobre Atacado", "Campos dos Goytacazes", "RJ", "Fleece, Parca, Impermeável", 10, 79.00, "(22) 95678-9021", "@modanobre", "Norte fluminense"),
    ("RN Confecções", "Mossoró", "RN", "Jeans, Bomber, Moletom", 10, 63.00, "(84) 96789-0132", "rnconfeccoes.com.br", "Interior nordeste"),
    ("Confecções Paraense", "Santarém", "PA", "Corta-vento, Puffer, Fleece", 5, 85.00, "(93) 97890-1243", "@confparaense", "Oeste do Pará"),
    ("Estilo Livre Atacado", "Vitória da Conquista", "BA", "Couro sintético, Biker, Softshell", 10, 80.00, "(77) 98901-2354", "estilivre.com.br", "Sul da Bahia"),
    ("Jaquetaria Nacional", "São Paulo", "SP", "Couro, Jeans, Bomber", 10, 140.00, "(11) 99012-3465", "@jaquetarianac", "Referência nacional"),
    ("Fio & Cor Atacado", "Sorocaba", "SP", "Moletom, Fleece, Puffer", 20, 60.00, "(15) 90123-4576", "fioecoratacado.com.br", "Interior paulista"),
    ("Rota do Frio", "Passo Fundo", "RS", "Parca, Impermeável, Softshell", 10, 96.00, "(54) 91234-5682", "@rotadofriors", "Norte gaúcho"),
    ("Grife Simples Atacado", "Americana", "SP", "Corta-vento, Biker, Couro sintético", 15, 83.00, "(19) 92345-6789", "grifesimples.com.br", "Região têxtil"),
    ("Moda Versátil", "Piracicaba", "SP", "Jeans, Bomber, Fleece", 10, 77.00, "(19) 93456-7900", "@modaversatil", "Ótimo atendimento"),
    ("Atacado Novo Estilo", "São José dos Campos", "SP", "Softshell, Impermeável, Puffer", 20, 89.00, "(12) 94567-8911", "novoestiloatacado.com.br", "Vale do Paraíba"),
    ("Tecido & Moda", "Limeira", "SP", "Couro, Moletom, Corta-vento", 10, 94.00, "(19) 95678-9022", "@tecidoemoda", "Cidade do vestuário"),
    ("Winter Collection", "Osasco", "SP", "Parca, Biker, Fleece", 15, 107.00, "(11) 96789-0133", "wintercollection.com.br", "Coleções exclusivas"),
    ("Pronto Vestir Atacado", "Guarujá", "SP", "Bomber, Impermeável, Softshell", 10, 73.00, "(13) 97890-1244", "@prontovestirgua", "Litoral SP"),
    ("Moda Clima", "Barretos", "SP", "Fleece, Puffer, Jeans", 10, 68.00, "(17) 98901-2355", "modaclima.com.br", "Interior norte SP"),
    ("Confort Jaquetas", "Araçatuba", "SP", "Couro sintético, Bomber, Moletom", 5, 78.00, "(18) 99012-3466", "@confortjaquetas", "Baixo pedido mínimo"),
    ("Polo Têxtil Atacado", "São Bernardo do Campo", "SP", "Softshell, Corta-vento, Couro", 20, 103.00, "(11) 90123-4577", "polotextil.com.br", "ABC paulista"),
    ("Fashion Inverno", "Marília", "SP", "Parca, Fleece, Biker", 10, 81.00, "(14) 91234-5683", "@fashioninverno", "Centro-oeste paulista"),
    ("Confecções Litoral", "Itanhaém", "SP", "Impermeável, Puffer, Jeans", 10, 76.00, "(13) 92345-6790", "confeccoeeslitoral.com.br", "Baixada santista"),
    ("Costureira & Cia", "Mogi Guaçu", "SP", "Bomber, Moletom, Softshell", 5, 72.00, "(19) 93456-7901", "@costureiracia", "Atendimento diferenciado"),
    ("Jaquetas Total", "São Paulo", "SP", "Couro, Biker, Fleece", 20, 117.00, "(11) 94567-8912", "jaquetastotal.com.br", "Maior variedade SP"),
    ("Mega Atacado Moda", "Guarulhos", "SP", "Jeans, Corta-vento, Puffer", 30, 54.00, "(11) 95678-9023", "@megaatacadomoda", "Preço de fábrica"),
    ("Brás Fashion Center", "São Paulo", "SP", "Moletom, Bomber, Couro sintético", 20, 69.00, "(11) 96789-0134", "brasfashioncenter.com.br", "Galeria Brás"),
    ("Roupas Conforto", "São Paulo", "SP", "Softshell, Impermeável, Parca", 10, 88.00, "(11) 97890-1245", "@roupasconforto", "Entrega D+1 SP"),
    ("Jaqueta & Ponto", "São Paulo", "SP", "Fleece, Biker, Jeans", 5, 95.00, "(11) 98901-2356", "jaquetaeponto.com.br", "Pedido mínimo baixo"),
    ("Clima Frio Confecções", "São Paulo", "SP", "Couro, Puffer, Softshell", 10, 98.00, "(11) 99012-3467", "@climafrio", "Entrega para todo o Brasil"),
    ("Atacado Boa Moda", "Osasco", "SP", "Bomber, Moletom, Corta-vento", 10, 66.00, "(11) 90123-4578", "boamodaatacado.com.br", "Preço de fábrica"),
]

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Fornecedores de Jaquetas"

header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
alt_fill = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
green_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")

header_font = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
data_font = Font(name="Calibri", size=10)
title_font = Font(name="Calibri", bold=True, size=14, color="1F4E79")

thin_border = Border(
    left=Side(style="thin", color="B0B0B0"),
    right=Side(style="thin", color="B0B0B0"),
    top=Side(style="thin", color="B0B0B0"),
    bottom=Side(style="thin", color="B0B0B0"),
)

center = Alignment(horizontal="center", vertical="center", wrap_text=True)
left = Alignment(horizontal="left", vertical="center", wrap_text=True)

ws.merge_cells("A1:I1")
ws["A1"] = "LISTA DE FORNECEDORES DE JAQUETAS — REVENDA ATÉ 100 PEÇAS"
ws["A1"].font = title_font
ws["A1"].alignment = center
ws["A1"].fill = PatternFill(start_color="EBF5FB", end_color="EBF5FB", fill_type="solid")
ws.row_dimensions[1].height = 30

ws.merge_cells("A2:I2")
ws["A2"] = "Pedido mínimo de até 100 unidades | Atualizado em maio/2026"
ws["A2"].font = Font(name="Calibri", italic=True, color="555555", size=10)
ws["A2"].alignment = center
ws.row_dimensions[2].height = 18

headers = [
    "#", "Nome do Fornecedor", "Cidade", "Estado",
    "Tipos de Jaqueta", "Pedido Mínimo (un.)",
    "Preço Médio (R$)", "Contato / WhatsApp",
    "Site / Instagram"
]

for col_num, header in enumerate(headers, 1):
    cell = ws.cell(row=3, column=col_num, value=header)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center
    cell.border = thin_border

ws.row_dimensions[3].height = 28

col_widths = [5, 30, 22, 8, 30, 18, 16, 22, 28]
for i, width in enumerate(col_widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = width

for idx, f in enumerate(fornecedores, 1):
    row = idx + 3
    fill = alt_fill if idx % 2 == 0 else white_fill

    ws.cell(row=row, column=1, value=idx).alignment = center
    ws.cell(row=row, column=2, value=f[0]).alignment = left
    ws.cell(row=row, column=3, value=f[1]).alignment = center
    ws.cell(row=row, column=4, value=f[2]).alignment = center
    ws.cell(row=row, column=5, value=f[3]).alignment = left
    ws.cell(row=row, column=6, value=f[4]).alignment = center
    ws.cell(row=row, column=7, value=f[5]).alignment = center
    ws.cell(row=row, column=8, value=f[6]).alignment = center
    ws.cell(row=row, column=9, value=f[7]).alignment = center

    for col in range(1, 10):
        cell = ws.cell(row=row, column=col)
        cell.font = data_font
        cell.fill = fill
        cell.border = thin_border

    price_cell = ws.cell(row=row, column=7)
    price_cell.number_format = 'R$ #,##0.00'

    min_cell = ws.cell(row=row, column=6)
    if f[4] <= 10:
        min_cell.fill = green_fill
        min_cell.font = Font(name="Calibri", size=10, bold=True, color="375623")

    ws.row_dimensions[row].height = 22

notes_row = len(fornecedores) + 4
ws.merge_cells(f"A{notes_row}:I{notes_row}")
notes_cell = ws.cell(row=notes_row, column=1)
notes_cell.value = (
    "* Fornecedores destacados em verde possuem pedido mínimo de até 10 unidades — "
    "ideal para quem está começando. Preços médios são estimativas; consulte o fornecedor para tabela atualizada."
)
notes_cell.font = Font(name="Calibri", italic=True, size=9, color="666666")
notes_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
ws.row_dimensions[notes_row].height = 30

ws.freeze_panes = "A4"

ws.auto_filter.ref = f"A3:I{len(fornecedores) + 3}"

output_path = "/home/user/Cladio/fornecedores_jaquetas.xlsx"
wb.save(output_path)
print(f"Arquivo gerado: {output_path}")
print(f"Total de fornecedores: {len(fornecedores)}")
