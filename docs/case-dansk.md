# Specialet på 90 sekunder — problem, metode og resultat

**Emne:** *Mixed-Frequency Volatility Modeling* (Aarhus Universitet, 2026)

## 1. Problemet

Finansielle data og makroøkonomiske nøgletal kommer ikke på samme tid. Kurser og markedsvariable opdateres dagligt eller oftere, mens inflation, BNP, ledighed og lignende typisk offentliggøres med lavere frekvens og forsinkelse.

Hvis man gør alle dataserier månedlige, mister man friske markedsinformationer. Hvis man derimod bruger makrotal, inden de faktisk var offentliggjort, risikerer man et kunstigt godt forecast.

**Mit spørgsmål var derfor:** Kan vi forbedre volatilitetsprognoser ved at kombinere information på forskellige frekvenser — og hvornår er den ekstra kompleksitet det værd?

## 2. Den tekniske tilgang

Jeg sammenlignede tre klassiske benchmarkfamilier (**AR, ARIMA og GARCH**) med mixed-frequency-metoder:

- **MIDAS:** direkte prognoser med vægtede lag af observerede variable.
- **MF-KF-1S:** en state-space-model, hvor et Kalman-filter estimerer en latent tilstand fra støjende observationer.
- **MF-KF-2S:** en model med flere latente komponenter for at skelne mellem hurtigere og langsommere bevægelser.

Jeg analyserede både **Log-OU- og CIR-simulationsmiljøer** og en empirisk anvendelse med et **S&P 500 log-OHLC realiseret-variansmål**. Alle modeller blev vurderet med samme tilgængelige informationsmængde, forecasttidspunkter og udgivelsesregler, så forskelle ikke skyldtes utilsigtet brug af fremtidsinformation.

De empiriske horisonter var **1, 5, 21 og 63 handelsdage**, med informationssæt fra et rent målsignal til makrodata, daglige markedsvariable og intradagsinformation.

## 3. Resultaterne

| Hovedresultat | |
|---|---:|
| Bedste mixed-frequency-model havde lavere RMSE end bedste benchmark | **18 af 20** sammenligninger |
| Gennemsnitlig RMSE-forbedring | **7,93 %** |
| Sammenligninger med støtte i en ensidet MSE-test på 10 %-niveau | **10 af 20** |

Resultaterne er **ikke et argument for, at den mest avancerede model altid er bedst**. Højfrekvent og daglig information kan være særligt værdifuld tæt på forecasttidspunktet, men mange målinger kan skabe redundans og usikker parameterestimation. Den største informationscase havde også et langt kortere evalueringsgrundlag: **11 mod 51 forecasttidspunkter**.

[Se de faktiske 20 resultater og deres forbehold](empirical-results.md).

## 4. Hvad jeg kan tage med ind i en virksomhed

Det vigtigste, jeg lærte, var ikke bare at implementere flere prognosemodeller, men at bygge en **retfærdig og reproducerbar sammenligning**:

- kende kvaliteten og timing af sine data;
- sammenligne med simple, stærke alternativer;
- skelne mellem en numerisk forbedring og statistisk sikker evidens;
- forstå, hvornår modelkompleksitet gør resultatet bedre eller dårligere;
- præsentere konklusionen i et sprog, der kan bruges til en beslutning.

Det kan overføres til eksempelvis finansiel risiko, demand forecasting, driftsanalyse, forretningsoptimering og datadrevet beslutningsstøtte.

## Kort mundtlig version

> I mit speciale undersøgte jeg, om man kan lave bedre volatilitetsprognoser ved at kombinere data, der opdateres med forskellige frekvenser. Jeg sammenlignede klassiske tidsseriemodeller med MIDAS og Kalman-filterbaserede state-space-modeller. En vigtig del var, at modellerne kun måtte bruge data, der faktisk var offentliggjort på prognosetidspunktet. Den bedste mixed-frequency-model klarede sig bedre end den bedste klassiske benchmark i 18 af 20 sammenligninger, med en gennemsnitlig RMSE-forbedring på 7,93 %. Men jeg fandt også, at ekstra information ikke altid hjælper, hvis den er redundant eller gør modellen for kompleks. Derfor handler min vigtigste læring både om modellering, datakvalitet og kritisk evaluering.

*Alle resultattal kommer fra det oprindelige speciale. Den særskilte Python-demo på GitHub bruger syntetiske data og er ikke kilden til disse tal.*
