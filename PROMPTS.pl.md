# Zgredek · Prompty po polsku

Otwórz folder startera w swoim asystencie. Zacznij od konfiguracji albo skopiuj prompt do zadania, które już prowadzisz. Fragmenty w nawiasach kwadratowych zastąp własnymi informacjami. Przykładowe sprawy i dane są fikcyjne. [README](README.md) opisuje konfigurację, strukturę folderów i polecenia terminalowe.

## Obejrzyj repozytorium po sklonowaniu

> Przeczytaj README.md i AGENTS.md. Wyjaśnij mi, dla kogo jest starter, jak zapisuje stan pracy i co pokazuje pierwszy przykład. Na razie obejrzyj tylko pliki z repozytorium.

Ten prompt działa od razu po sklonowaniu. Lokalny `workshop.json` powstaje podczas konfiguracji.

## Pierwsze uruchomienie

> Przeczytaj AGENTS.md w tym folderze. Rozpoznaj warsztat po jego pliku konfiguracyjnym. Jeśli to pierwszy start, utwórz konfigurację roboczą i zadaj mi po kolei pytania o moją rolę, preferowany język dokumentacji, dostępne źródła, granice dostępu do danych i jedną powtarzalną czynność architektoniczną. Zapisz odpowiedzi, pokaż mapę folderów i zaproponuj pierwszy typ sprawy. Zacznijmy od danych przykładowych.

## Pisz prosto

> Zacznij od wyniku albo od decyzji, którą mam podjąć. Pisz po polsku i wyjaśnij tylko te skróty, które są potrzebne. Powiedz, co sprawdziłeś, co z tego wynika i jaki jest następny krok. Jeśli potrzebujesz mojej decyzji, zadaj jedno konkretne pytanie i wyjaśnij konsekwencje opcji.

Ta [zasada komunikacji](.agents/rules/communication.md) jest częścią startera. Powyższy prompt przydaje się także wtedy, gdy chcesz poprosić o prostsze wyjaśnienie w trakcie rozmowy.

## Pierwsze ćwiczenie w dwóch rozmowach

**Rozmowa 1 · Otwórz sprawę i zostaw po sobie ślad**

> Rozpocznij dzień. Moją jedyną sprawą jest zgłoszenie A z examples/share-requests.md. Zapisz je w skrzynce wejściowej i otwórz sprawę service-portal/daily-totals. Zapisz w briefie fakty ze źródłami, pytania i kolejny krok. Dodaj do dnia wpis z odsyłaczem do sesji tej sprawy. Zostaw dzień otwarty. Korzystaj wyłącznie z danych przykładowych.

**Rozmowa 2 · Wznów z plików i sprawdź rozbieżności**

> Wznów dzisiejszą pracę z plików w tym folderze. Znajdź sprawę daily-totals, przeczytaj aktualny brief i ostatni istotny wpis w dzienniku. Pokaż, gdzie skończyliśmy i kto ma teraz wykonać kolejny krok. Porównaj przykładowe dane Jira i Confluence z examples/atlassian. Dopisz rozbieżności i proponowane kroki do dziennika dnia. Na koniec zamknij dzień i zapisz, od czego zacząć jutro.

## Przejście z Copilota do Claude Code

W Copilocie wykonaj pierwszą część ćwiczenia i zapisz wynik w plikach. Otwórz ten sam folder w Claude Code i wklej:

> Przeczytaj AGENTS.md i wznów sprawę service-portal/daily-totals z plików. Wskaż bieżący brief, ostatni wpis sesji i zapisany następny krok. Wygeneruj PNG widoku C2 RequestContainers z przykładowego modelu. Dodaj do tej samej sprawy odsyłacz do obrazu i klucz widoku źródłowego.

Setup obu klientów jest w [README](README.md#use-the-workshop-with-your-assistant).

## Dzień pracy, wrzutki i sprawy

**Rozpocznij dzień**

> Rozpocznij albo wznów dzisiejszy dzień. Przejrzyj lokalny inbox i briefy otwartych spraw. Zaproponuj kolejność pracy, wskaż blokady i zapisz priorytety w dzienniku dnia. W trakcie pracy dopisuj istotne wyniki z odsyłaczami do sesji spraw.

**Zamknij dzień**

> Zamknij dzień. Przejrzyj jego wpisy i briefy spraw, których stan się zmienił. Zapisz wyniki, decyzje w toku, blokady oraz pierwszy krok na kolejny dzień. Wskaż, kto powinien go wykonać.

**Zapisz wrzutkę**

> Zapisz poniższy materiał w skrzynce wejściowej do późniejszego przejrzenia. Zachowaj źródło i datę. Jeśli powiązanie ze sprawą jest jednoznaczne, dodaj odsyłacz. Na tym etapie tylko zapisz materiał. [Wklej treść lub odsyłacz do zatwierdzonego źródła.]

**Otwórz i przeanalizuj sprawę**

> Otwórz sprawę [nazwa lub identyfikator] w kontekście [kontekst]. Ustal typ sprawy. Zapisz cel, fakty ze źródłami, ograniczenia, otwarte pytania i osobę odpowiedzialną za następny krok. Zachowaj wynik w briefie i zapisz podsumowanie sesji.

**Wznów sprawę bez starego czatu**

> Przeczytaj AGENTS.md. Odszukaj brief i ostatni istotny wpis sesji dla sprawy [identyfikator]. Powiedz, gdzie skończyliśmy i na czym opierasz ten wniosek. Sprawdź, czy kolejny krok nadal jest aktualny. Jeśli możesz go wykonać w uzgodnionym zakresie, wykonaj go i zapisz wynik.

## Architektura, weryfikacja i rozwój warsztatu

**Zaprojektuj zmianę i zapisz propozycję decyzji**

> Na podstawie briefu [identyfikator] opisz obecny i proponowany przebieg, także dla spóźnionego eksportu danych. Przygotuj widok kontekstu C1 i widok kontenerów C2 oraz propozycję ADR. Podeprzyj istotne twierdzenia źródłami, wskaż brakujące decyzje i sprawdź diagramy w Structurizr.

**Zdiagnozuj powtarzający się problem**

> Przeczytaj zapis poprzednich prób dla sprawy [identyfikator]. Wskaż, które obserwacje się ze sobą nie zgadzają. Zaproponuj najmniejsze sprawdzenie, które pozwoli odróżnić możliwe wyjaśnienia. Jeżeli jest w uzgodnionym zakresie, wykonaj je. Zapisz wynik i zaktualizuj brief.

**Oceń wynik pilotażu lub wdrożenia**

> Porównaj surowe obserwacje z uzgodnionym wynikiem pilotażu, grupą uczestników i warunkami wdrożenia. Uwzględnij obejścia i luki w danych. Zaproponuj, co rozszerzyć, poprawić, uprościć, wycofać albo jeszcze sprawdzić. Zapisz uzasadnienie i wskaż osobę uprawnioną do podjęcia decyzji.

**Sprawdź zmianę przed odbiorem**

> Porównaj aktualny rezultat ze stanem zapisanym przed zmianą. Sprawdź uzgodniony przebieg użytkownika, zmienione pliki i powiązane odsyłacze. Zapisz, co sprawdziłeś, co pozostało otwarte, jak wycofać zmianę i kto decyduje o odbiorze.

**Zapisz dowód z Playwright**

> Użyj lokalnej strony testowej z examples. Sprawdź tytuł strony zgodnie z docs/tools.md. Zapisz zrzut ekranu i wynik JSON. Podaj, co rzeczywiście zaobserwowałeś i czy ograniczenia środowiska wpłynęły na próbę.

**Udoskonal warsztat**

> Porównaj wpisy z pracy nad zgłoszeniem A i zgłoszeniem B. Znajdź jeden powtarzający się problem i wskaż konkretne wpisy, które go pokazują. Użyj Architecture Skill Canvas, żeby zaproponować najmniejszą zmianę instrukcji albo skilla. Sprawdź propozycję na obu sprawach i zapisz wynik do mojej decyzji.

**Przygotuj prezentację do decyzji**

> Na podstawie briefu i propozycji ADR przygotuj krótką prezentację dla właściciela usługi. Zacznij od konkretnego przykładu z pracy, pokaż warianty i nazwij decyzję, której potrzebujemy. Dodaj notatki dla prowadzącego, wyeksportuj prezentację dostępnym narzędziem i sprawdź rezultat.

## Jira i Confluence

**Powiąż brief z Jirą i Confluence**

> Powiąż brief [identyfikator] ze zgłoszeniem Jira [link] i stroną Confluence [link]. Zweryfikuj witrynę i identyfikatory przez zatwierdzony odczyt. Dla każdego pola zaproponuj źródło prawdy i kierunek synchronizacji. Zapisz mapę i zaznacz pola wymagające uzgodnienia.

**Sprawdź zmiany na starcie dnia**

> Rozpocznij dzień. Dla sprawy [identyfikator] sprawdź wskazane zgłoszenie Jira i stronę Confluence względem ostatnich zweryfikowanych wersji. Zapisz rozbieżności, ich znaczenie, źródła i kolejne działania w dzienniku dnia. Przygotuj podgląd zmian do przeglądu.

**Przygotuj publikację i zweryfikuj wynik**

> Przygotuj aktualizację zatwierdzonej sekcji decyzji na stronie Confluence oraz powiązanego zgłoszenia Jira. Pokaż dokładne cele, bieżące wersje i treść zmiany. Po mojej zgodzie sprawdź wersje tuż przed zapisem, a potem odczytaj każde miejsce i porównaj rezultat z uzgodnioną treścią. Zapisz oddzielnie wyniki potwierdzone, konflikty i elementy w toku.


## Pełna analiza zmiany architektonicznej

> Przeprowadź sprawę [identyfikator] przez etapy z docs/change-assessment.md. Sprawdź kompletność zgłoszenia i przygotuj propozycję uzupełnienia braków. Odczytaj właściwą wersję modelu. Oceń wykonalność, sposób użycia danych i, jeśli rozwiązanie już działa, dostępne dowody z produkcji. Przygotuj AS-IS, propozycję TO-BE, scenariusze i wyniki przeglądu. Na końcu rozpisz pakiety prac, migrację, testy i gotowość do kodowania. Przy każdym otwartym ustaleniu wskaż, kto podejmuje decyzję.

> Przygotuj cztery czytelne obrazy: C1 i C2 dla AS-IS oraz C1 i C2 dla proponowanego TO-BE. Oprzyj je na sprawdzonych widokach modelu Structurizr. Wyeksportuj model, przygotuj osobne układy i użyj tools/render_architecture.py do zapisania PNG. Sprawdź etykiety, strzałki i czytelność obrazów. Zapisz źródło i wersję modelu przy wynikach.

> Z docelowych diagramów i zatwierdzonych decyzji przygotuj pakiety prac. Powiąż każdy pakiet z elementem modelu lub integracją, testem odbioru i zależnościami. Wskaż kolejność migracji i sposób wycofania zmiany. Sprawdź instrukcje repozytorium i wskaż pierwszą pracę gotową do przekazania zespołowi. Zakończ na przekazaniu do kodowania.
