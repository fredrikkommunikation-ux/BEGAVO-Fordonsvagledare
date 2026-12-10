# BEGAVO Fordonsvägledare

Fristående tjänst för teknisk fordonsvägledning och källbaserat beslutsstöd.

> **Viktigt:** Fordonsvägledaren ger vägledning, inte garantier. Ett svar är inte ett myndighetsbeslut, ett besiktningsbeslut eller ett löfte om godkännande. Uppgifter måste kontrolleras mot aktuella föreskrifter, fordonstillverkarens instruktioner och fordonets faktiska utförande innan de används i praktiken.

## Syfte

Hjälpa användaren att hitta och förstå tillförlitlig teknisk information om fordon. Tjänsten ska hellre säga att underlag saknas än att gissa.

## Områden

- **OBD-uttag:** placering per märke, modell, årsmodell och variant, inklusive eventuell demontering av täckpaneler.
- **Bromsprov på fyrhjulsdrivna fordon:** fordons- och drivlineanpassad metod. Ingen generell slutsats enbart utifrån modellnamn.
- **Kopplingsanordningar:** fasta, demonterbara, elektriskt infällbara och andra typer. Kontrollpunkter och tillverkaranvisningar ska hållas isär från typgodkännande och installationskrav.
- **Regler och tekniska källor:** relevanta svenska föreskrifter, myndighetsinformation, EU-regler och tillverkaruppgifter.
- **Fler fordonsområden:** exempelvis A-traktor, traktor B, husbil, släp, vikter, axellaster, däck och fälgar.

## Käll- och verifieringsprinciper

Varje konkret teknisk uppgift ska, när det är möjligt, ange:

1. Exakt fordon eller komponent som uppgiften gäller.
2. Källa med direktlänk och dokument-/versionsuppgift.
3. Datum då källan kontrollerades.
4. Vad källan faktiskt stödjer – och vad den inte säger.
5. En tydlig status:
   - **Verifierad källa:** uppgiften stöds direkt av en relevant primärkälla.
   - **Tillverkaruppgift krävs:** fordonsspecifik instruktion behöver hämtas.
   - **Ej verifierad:** underlaget räcker inte för en säker slutsats.

Skilj alltid mellan bindande regler, myndighetsvägledning, tillverkarinstruktioner och allmän teknisk information. En sökträff eller sammanfattning är inte i sig bevis för vad en föreskrift kräver.

## Säkerhetsprinciper

- Gissa aldrig OBD-placering, bromsprovsmetod, gränsvärden eller kontrollkriterier.
- Generalisera inte mellan årsmodeller, motoralternativ eller olika fyrhjulsdriftsystem.
- Om fordonsidentifiering eller källa saknas ska tjänsten fråga efter nödvändiga uppgifter eller tydligt avstå från en slutsats.
- Beräkningar ska visa indata, antaganden, enheter och mellanresultat.
- Användaren ansvarar för att kontrollera originalkällor och tillämplighet innan ett beslut fattas.

## Avgränsning och integritet

Detta repository är separat från BEGAVO:s marknadsplats. Det ska inte innehålla marknadsplatsens annonser, kunduppgifter, privata administration eller inloggningsuppgifter.

Lägg aldrig API-nycklar, lösenord, personuppgifter eller andra hemligheter i källkoden. Eventuell framtida backend och datalagring ska utformas separat och med minsta möjliga personuppgiftsbehandling.

## Kostnad och drift

Projektet byggs och testas kostnadsfritt. Lägg inte till betalningar, prenumerationer, betalda API:er eller uppgraderingar utan uttryckligt godkännande.

## Föreslagen arbetsordning

1. Fastställ fristående teknisk grund och ansvars-/integritetstexter.
2. Bygg OBD-register med källor och verifieringsstatus.
3. Bygg fordons- och drivlinebaserat stöd för bromsprov.
4. Bygg register och kontrollstöd för kopplingsanordningar.
5. Testa varje område mot primärkällor innan det görs tillgängligt för användare.

**Status:** Projektets grundprinciper är dokumenterade. Funktionalitet, databas och drift är ännu inte driftsatta eller verifierade.
