param(
    [Parameter(Position=0)][string]$Pergunta,
    [ValidateSet("geral","cliente")][string]$Escopo="geral",
    [switch]$Indexar,
    [switch]$Testar,
    [ValidateRange(1,15)][int]$Limite=5
)
$python = "$HOME/AppData/Local/FluigRAG/venv/Scripts/python.exe"
if ($Indexar) {
    & $python -X utf8 "$PSScriptRoot/rag.py" indexar
} elseif ($Testar) {
    & $python -X utf8 "$PSScriptRoot/testes.py"
} elseif ($Pergunta) {
    & $python -X utf8 "$PSScriptRoot/rag.py" consultar $Pergunta --escopo $Escopo -k $Limite
} else {
    throw 'Informe uma pergunta ou use -Indexar ou -Testar.'
}
if ($LASTEXITCODE -ne 0) { throw 'Falha ao executar o RAG Fluig.' }
