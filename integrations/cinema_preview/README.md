# Cinema preview · Varginha 0001

Etapa **manual** de composição da Engine V2.1, antes da timeline de revisão. Não é outro motor ou workflow. Qwen V2 e a versão aprovada da introdução não são alterados. B4 continua em HOLD; este adaptador não aprova, não despacha o Runflow e não publica.

1. **Arte e direitos:** selecione um plano com causa narrativa para o movimento. Prepare três PNGs 16:9 do mesmo tamanho e com o mesmo registro: fundo limpo, sujeito recortado com alpha e primeiro plano com alpha. Mantenha fora do repositório público os arquivos de trabalho, fontes não liberadas e anexos privados. Não transforme material de contexto em arquivo histórico.
2. **Fotografia:** use o adaptador Blender para posicionar planos a profundidades diferentes e animar a câmera com easing. Não retocar, cortar ou reexportar o arquivo da introdução aprovada para esse teste; use uma cópia independente de assets autorizados.
3. **Montagem:** importe apenas os planos compostos no Kdenlive, em faixas separadas de narração, ambiência, música e títulos. Use proxies para edição, não como master. Para uma transição narrativa, antecipe o som do plano seguinte; use dissolve apenas se houver passagem de tempo ou outra razão editorial.
4. **Revisão:** abra os frames inicial, médio e final; checar bordas dos recortes, movimento relativo, oclusão, leitura de texto em largura de 360 px, sincronia e ausência de mudança de voz. A prévia é candidata, não aprovação da intro nem decisão sobre B4/B5. Direitos e aprovador independente continuam sujeitos ao contrato longo.

## Rodar o adaptador

Requisitos locais: Blender com Cycles CPU disponível e FFmpeg/ffprobe para exportação/verificação. O editor Kdenlive e MLT são opcionais para o teste do plano; para montagem use o editor, sem criação de workflow. Binários ausentes devem ser obtidos do fornecedor oficial, sem atualizações obrigatórias ou downloads pelo adaptador.

```sh
blender -b --factory-startup --python-exit-code 1 \
  --python integrations/cinema_preview/parallax_blender.py -- \
  --background background.png --subject subject.png --foreground foreground.png \
  --output nova_pasta_de_plano --frames 72 --width 960 --height 540 --travel 0.14 --render
ffmpeg -n -framerate 24 -i nova_pasta_de_plano/frame_%04d.png \
  -c:v libx264 -pix_fmt yuv420p plano_para_timeline.mp4
```

Saída: `shot.blend` com imagens empacotadas e, quando solicitado, sequência PNG. Nada é renderizado sem `--render`; o diretório de saída deve ser novo. A criação do plano não altera a mídia de origem. Use arquivos locais confiáveis; não use arquivos de evidência como cenário sem autorização e classificação adequadas.

## Repetir o teste offline

```sh
python integrations/cinema_preview/smoke.py
```

O teste usa três camadas sintéticas e dois tons de referência, sem material do episódio. Verifica movimento relativo dos três planos, exportação pela MLT (backend de vídeo usado pelo Kdenlive), presença de áudio, 40 quadros a 24 fps após sobreposição de 8 quadros, e decodificação completa. Não prova a usabilidade da interface gráfica, a qualidade do corte criativo ou desempenho no Windows do usuário.

Para rollback, remova a integração opcional e aponte a revisão para a versão anterior. Nenhuma mudança no contrato de providers, na fila, nos workflows ou nas travas de produção é necessária.
