
@echo off
title Atualizando repositorio no GitHub

echo ========================================
echo       ATUALIZANDO PROJETO NO GITHUB
echo ========================================
echo.

cd /d "%~dp0"

echo [1/3] Adicionando arquivos...
git add .

if errorlevel 1 goto erro

git diff --cached --quiet
if not errorlevel 1 goto sem_alteracoes

echo.
echo [2/3] Registrando alteracoes...
git commit -m "Aula2"

if errorlevel 1 goto erro

echo.
echo [3/3] Enviando para o GitHub...
git push

if errorlevel 1 goto erro

echo.
echo ========================================
echo       ATUALIZACAO CONCLUIDA!
echo ========================================
goto fim

:sem_alteracoes
echo.
echo Nenhuma alteracao nova para enviar.
goto fim

:erro
echo.
echo Ocorreu um erro durante a atualizacao.
echo Verifique as mensagens acima.

:fim
echo.
pause
