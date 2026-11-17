#CRUD /event
'''2. Wydarzenia (events):
   - POST /events – tworzenie wydarzenia (wymaga auth)
   - GET /events – lista wydarzeń zalogowanego użytkownika (z paginacją: skip, limit)
   - GET /events/{event_id} – szczegóły wydarzenia (tylko właściciel lub admin)
   - PUT /events/{event_id} – aktualizacja (tylko właściciel)
   - DELETE /events/{event_id} – usunięcie (właściciel lub admin)
   - PATCH /events/{event_id}/confirm – oznaczenie jako potwierdzone

   3. Filtrowanie i sortowanie:
   - GET /events?status=planned – filtruj po statusie (planned, confirmed, cancelled)
   - GET /events?priority=high – filtruj po priorytecie (low, medium, high)
   - GET /events?sort_by=event_date&order=asc – sortowanie (sort_by: created_at lub event_date; order: asc lub desc)'''