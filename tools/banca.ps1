# Abre o Claude Code para a banca, com a Luzia lendo a cópia do perfil sem dados da empresa.
# A cópia é criada antes por: python tools/perfil_banca.py --origem ~/.luzia --destino ~/.luzia-banca
# Os seus dados reais (~/.luzia) não são lidos nem alterados nesta sessão.

$perfil = Join-Path $HOME '.luzia-banca'
if (-not (Test-Path $perfil)) {
    Write-Host "Falta a cópia do perfil. Rode antes: python tools/perfil_banca.py --origem ~/.luzia --destino ~/.luzia-banca"
    exit 1
}

# O painel da Luzia usa a porta 8501. Se o painel dos dados reais estiver aberto, o da banca não sobe.
$porta = Get-NetTCPConnection -LocalPort 8501 -State Listen -ErrorAction SilentlyContinue
if ($porta) {
    Write-Host "A porta 8501 está em uso (provavelmente o painel com os seus dados reais)."
    Write-Host "Feche-o antes: Stop-Process -Id $($porta[0].OwningProcess)"
    exit 1
}

$env:LUZIA_PRIVATE = $perfil
$env:LUZIA_HOME = $perfil  # 0.6: os contextos da banca ficam na cópia; o registro real (~/.luzia/contextos.json) nunca é lido
# As centelhas pedem "uma consulta deste repositório": numa pasta vazia a conversão não tem o que olhar.
# A banca trabalha num clone do código público da Luzia (versão do commit fixado abaixo), que tem SQL, Python e arquitetura reais
# e nada da empresa. É um clone à parte: o que a banca mudar não toca o seu repositório.
$pasta = Join-Path $HOME 'luzia-banca-demo'
if (-not (Test-Path (Join-Path $pasta '.git'))) {
    git clone --quiet 'C:/Repositorio/luzia' $pasta
    if ($LASTEXITCODE -ne 0) { Write-Host "Não consegui clonar a Luzia em $pasta"; exit 1 }
    git -C $pasta checkout --quiet 7f8e0fd
}
Set-Location $pasta
Write-Host "Luzia lendo $perfil. Para a banca: /luzia:acender SQL e depois /luzia:converter <título>"
claude
