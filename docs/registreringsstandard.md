# Registreringsstandard – BEGAVO Fordonsvägledare

Det här dokumentet styr hur tekniska uppgifter får läggas in i kunskapsregistren. Målet är att varje sökträff ska vara spårbar, avgränsad och begriplig.

## 1. Grundregel

En uppgift får aldrig bli sökbar som verifierad bara för att den verkar rimlig eller återkommer på flera sekundära webbplatser. Den måste stödjas av en källa som faktiskt gäller det fordon, den komponent och den variant som posten beskriver.

Om underlaget inte räcker ska posten utelämnas eller märkas tydligt som ej verifierad. Sökfunktionen ska inte omvandla osäkerhet till ett säkert svar.

## 2. Obligatoriska uppgifter för varje fordonsfall

Varje post ska innehålla, där fälten är relevanta:

- Tillverkare och modell.
- Årsmodell från och med samt till och med.
- Motor, drivlina, växellåda, kaross eller annan variant som påverkar uppgiften.
- Marknad/land när utförandet kan skilja sig.
- Själva tekniska uppgiften med tydliga enheter och avgränsningar.
- Källtyp, exakt dokumenttitel och direktlänk.
- Sida, avsnitt, paragraf eller bilaga.
- Dokumentversion/revision när sådan finns.
- Datum då källan kontrollerades.
- Verifieringsstatus och eventuella begränsningar.

Saknas en uppgift som behövs för att avgöra tillämpligheten ska posten inte beskrivas som verifierad.

## 3. Källornas ordning

Använd i första hand:

1. Gällande lag, förordning och myndighetsföreskrift i officiell publicering.
2. Relevant myndighetsinformation för tillämpning och vägledning.
3. Fordonstillverkarens instruktionsbok, verkstadsinformation eller tekniska meddelande.
4. Tillverkaren av den monterade komponentens instruktioner och godkännandedokument.
5. Annan teknisk källa endast som komplettering, aldrig som ersättning när primärkälla krävs.

En startsida eller generell portalsida är inte tillräcklig källa för ett specifikt tekniskt påstående. Länka till den exakta handlingen eller sidan när det går.

## 4. Statusvärden

Använd endast dessa statusvärden:

- `verified`: källan stöder uttryckligen uppgiften för den angivna omfattningen.
- `manufacturer_info_required`: rätt fordons- eller produktinformation måste hämtas från tillverkaren innan slutsats kan ges.
- `unverified`: källan saknas, är otillräcklig, motsägelsefull eller gäller inte säkert rätt variant.

Statusen `verified` betyder inte att tjänsten garanterar ett besiktningsutfall eller myndighetsbeslut.

## 5. Särskilda krav per register

### OBD-uttag
Dokumentera exakt placering, åtkomstväg, eventuell panel/lucka och om verktyg krävs. Ange vänster-/högerstyrning och marknad om det påverkar placeringen. Dra inte slutsatser mellan närliggande årsmodeller.

### Fyrhjulsdrift och bromsprov
Identifiera drivlinearkitektur, växellåda och relevant fordonsvariant. Ange uttryckligen om en viss provmetod är tillåten, förbjuden, villkorad eller okänd. Alla hastighets-, tids- och belastningsgränser måste ha uttryckligt källstöd. Om tillverkarens instruktion saknas ska tjänsten avstå från att rekommendera en provmetod.

### Kopplingsanordningar
Identifiera både fordonet och den faktiskt monterade kopplingsanordningen. Dokumentera typ, tillverkare, modell/artikelnummer, märkning, låsning/indikering och relevanta instruktioner. D-värde, S-värde, åtdragningsmoment och andra tekniska värden kräver källa och enhet. Håll kontroll vid besiktning åtskild från installations-, användnings- och typgodkännandekrav.

## 6. Arbetsflöde innan en post publiceras

1. Identifiera exakt fordon eller komponent.
2. Hämta originalkälla och kontrollera att den gäller rätt variant.
3. Anteckna dokumenttitel, version, avsnitt/sida och direktlänk.
4. Skriv endast det som källan faktiskt stödjer.
5. Ange årsmodellintervall, marknad och begränsningar.
6. Låt en andra kontroll göras för säkerhetskritiska uppgifter när det är möjligt.
7. Kontrollera att JSON-filen är giltig och att sökfunktionen visar status och källa korrekt.
8. Spara kontrolldatum.

## 7. När källor motsäger varandra

- Publicera inte en förenklad slutsats.
- Kontrollera dokumentens datum, revision, marknad och fordonsvariant.
- Prioritera inte automatiskt en nyare sekundärkälla framför en relevant originalinstruktion.
- Markera posten som `unverified` tills motsägelsen har retts ut.
- Beskriv kort vad som inte går att fastställa.

## 8. Språk i användargränssnittet

Skriv på enkel svenska. Förklara facktermer när de behövs. Visa alltid:

- vilket fordon/utförande svaret gäller,
- vad källan säger,
- vad användaren behöver kontrollera,
- verifieringsstatus,
- att vägledningen inte garanterar godkännande eller ersätter gällande regler och originalinstruktioner.

## 9. Integritet och säkerhet

Lägg inte in registreringsnummer, chassinummer, ägaruppgifter, kontaktuppgifter eller andra personuppgifter i offentliga exempelposter. Använd aldrig kunduppgifter från marknadsplatsen. Lägg inte in lösenord, API-nycklar eller andra hemligheter i repositoryt.

## 10. Ändringshistorik

Ändra en post när källan uppdateras eller när ett fel upptäcks. Behåll tydlig Git-historik via commitmeddelanden. Om uppgiften inte längre kan styrkas ska statusen sänkas eller posten tas bort från sökresultaten.
