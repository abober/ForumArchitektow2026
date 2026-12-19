# AI-First | Zgredek | Wariant A

**Instrukcja dla autorki**  
Do formularza skopiuj akapity pod odpowiednimi nagłówkami. Nazwy plików wskazują załączniki. Tego dokumentu nie dołączaj do zgłoszenia. Pola współautorów są opcjonalne i dotyczą autorów zgłaszanej pracy. Poniższe odpowiedzi opisują wersję przygotowaną do oceny.

## Tytuł projektu

Zgredek – wstępna analiza zmiany architektonicznej z wykorzystaniem AI

## Wariant projektu

A – Skill

## 1. Dla kogo jest skill?

Dla architekta rozwiązań lub analityka, który dostaje zgłoszenie zmiany i musi ustalić, jakie decyzje można już przygotować, jakich informacji brakuje i kto powinien je potwierdzić.

## Jakie zadanie wykonuje? Podaj przykład scenariusza użycia

Zgredek przygotowuje wstępną analizę zmiany. Przykładowo zespół raportowy chce mierzyć czas rozwiązania każdego zgłoszenia. Ma zgodę na odczyt agregatów. Skill sprawdza osobno zakres zgody, szczegółowość dostępnych danych i definicję zdarzenia „rozwiązano”. Wskazuje, co blokuje pobranie danych, do kogo skierować pytania i jakie warianty można bezpiecznie sprawdzić. Decyzję podejmuje człowiek.

## 2. Jakie dane wejściowe przyjmuje skill?

Każde uruchomienie wymaga jednego krótkiego opisu zmiany w Markdown. Ponumerowane zdania opisują cel, stan obecny, dostępne dane, reguły lub ograniczenia. Załącznik zawiera instrukcję i trzy niezależne przypadki syntetyczne. A dotyczy dziennych zestawień do godziny 9.00, B raportowania czasu rozwiązania pojedynczego zgłoszenia, a C korekty faktury przy zamknięciu okresu. Z materiałów wejściowych usunięto podpowiedzi i wzorcowe odpowiedzi.

**Przykładowe dane wejściowe** — `input.zip`

## 3. Jaki jest wynik działania skilla?

Wynikiem jest krótka analiza w Markdown. Zawiera cel, przytoczone źródła, ustalenia, wpływ zmiany, porównanie wariantów, proponowane testy oraz pytania do osób odpowiedzialnych za dalsze decyzje. W przypadku C Zgredek wykrył sprzeczność między obowiązującą regułą a wnioskiem o korektę po zamknięciu okresu. Wskazał, że można analizować wariant przed zamknięciem, a wyjątek wymaga osobnej decyzji. Skill nie zatwierdza zmiany ani nie modyfikuje modelu.

**Przykładowe dane wyjściowe** — `output.zip`

## Jak testowałeś wynik skilla?

Asystent AI w ChatGPT zastosował instrukcje skilla do trzech znanych przypadków w jednej sesji. Wyniki porównano ze źródłami pod kątem zakresu zgody, brakujących danych i zachowania warunków biznesowych. Po pierwszej analizie dodano kontrolę dosłownej zgodności cytatów. Pierwsze wersje zawierały parafrazy i przeszły 23 z 26 kontroli. Po zmianie szablonu i poprawieniu sekcji dowodów wszystkie 26 kontroli przeszło pomyślnie. Osobny skrypt w Pythonie wykrył też pięć celowych zmian w kopiach wyników, m.in. rozszerzenie zgody i odwrócenie warunku korekty. Skrypt sprawdza zapisane teksty. Trafność wniosków wymaga oceny człowieka. Załącznik zawiera wyniki, raport, skrypt i instrukcję powtórzenia próby.

## 4. Załącz skill

`skill.zip`

## 5. Czy skill wykorzystuje zewnętrzne narzędzia, łączy się np. do Jira przez MCP?

**Pozostaw pole niezaznaczone.** W tej wersji skill korzysta z dostarczonych tekstów. Oddzielny skrypt weryfikacyjny jest opcjonalny i nie jest wywoływany przez skill.

## Uwagi (opcjonalnie)

Projekt wykorzystuje publiczny warsztat Zgredek z Forum Architektów IT 2026. Przy pomocy AI wyodrębniono z niego skill analyze-architecture, przygotowano samodzielny zestaw reguł i dopracowano format wyniku. Przykłady A i B pochodzą z warsztatu. C jest syntetyczną adaptacją fragmentu scenariusza Architecture Lab. Zakres obejmuje wstępną analizę zmiany. Materiały są po angielsku. Do uruchomienia wystarczy asystent AI z dostępem do treści plików.

https://github.com/abober/ForumArchitektow2026
