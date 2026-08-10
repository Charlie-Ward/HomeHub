export const config = {

    apiUrl:
    import.meta.env.VITE_API_URL
    ??
    "http://localhost:8000/api/v1",


    weatherRefresh:
    15 * 60 * 1000,


    calendarRefresh:
    5 * 60 * 1000,

}