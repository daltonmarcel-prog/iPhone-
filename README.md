# iPhone Calendar Events

Script para gerar arquivos `.ics` (formato padrão de convite de calendário) que podem ser
importados manualmente no app Calendário do iPhone.

## Uso

```bash
python3 create_event.py \
  --title "Reunião de equipe" \
  --start "2026-07-28T15:00" \
  --duration 60 \
  --location "Escritório" \
  --description "Pauta: revisão do projeto" \
  --alarm 30 \
  --output reuniao.ics
```

### Parâmetros

| Parâmetro | Obrigatório | Descrição |
|---|---|---|
| `--title` | sim | Título do evento |
| `--start` | sim | Data/hora de início em ISO 8601 (`2026-07-28T15:00`) ou apenas data (`2026-07-28`) para eventos de dia inteiro |
| `--end` | não | Data/hora de término. Se omitido, usa `--duration` |
| `--duration` | não | Duração em minutos a partir do início (padrão: 60) |
| `--location` | não | Local do evento |
| `--description` | não | Notas/descrição |
| `--all-day` | não | Marca o evento como dia inteiro |
| `--alarm` | não | Lembrete em minutos antes do evento (ex: `30`) |
| `--output` | não | Caminho do arquivo `.ics` gerado (padrão: `event.ics`) |

## Importando no iPhone

Depois de gerar o arquivo `.ics`, escolha uma das opções:

1. **AirDrop**: envie o arquivo `.ics` do computador para o iPhone via AirDrop e toque para abrir — o iOS oferece "Adicionar ao Calendário".
2. **E-mail**: anexe o `.ics` a um e-mail para você mesmo, abra no iPhone e toque no anexo.
3. **App Arquivos / iCloud Drive**: salve o `.ics` em uma pasta do iCloud Drive acessível pelo iPhone e abra pelo app Arquivos.

Em qualquer um dos casos, tocar no arquivo `.ics` abre a tela de prévia do evento com um botão para adicioná-lo ao Calendário.
