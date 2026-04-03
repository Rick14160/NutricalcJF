@echo off
title NutriCalc - LogomaniaJF
echo Iniciando o site NutriCalc...
python iniciar_site.py
if errorlevel 1 (
    echo.
    echo ERRO: Python nao encontrado.
    echo Instale o Python em https://python.org e tente novamente.
    pause
)
