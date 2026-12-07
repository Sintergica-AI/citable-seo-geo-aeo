# Plantillas de datos estructurados (JSON-LD)

Reglas:
- Se insertan en `<script type="application/ld+json">`. En Next.js, con un componente que haga `JSON.stringify` en el servidor.
- Solo se marca lo que se ve en la página. Nada de reseñas, calificaciones, precios u ofertas que no existan.
- URL absolutas. Un `@id` estable por entidad (p. ej. `https://dominio.com/#organization`) para enlazar tipos entre páginas.
- Si el proyecto prohíbe publicar precios, se omite `offers` por completo.
- Los textos `‹entre comillas angulares›` se sustituyen; los campos que no apliquen se borran.

## Organization (home y Nosotros)
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://‹dominio›/#organization",
  "name": "‹Nombre legal o comercial›",
  "url": "https://‹dominio›/",
  "logo": "https://‹dominio›/‹logo›.png",
  "description": "‹Frase canónica de la empresa›",
  "foundingDate": "‹AAAA›",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "‹Calle y número›",
    "addressLocality": "‹Ciudad›",
    "addressRegion": "‹Estado›",
    "postalCode": "‹CP›",
    "addressCountry": "‹MX›"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "email": "‹correo›",
    "contactType": "sales",
    "availableLanguage": ["es", "en"]
  },
  "sameAs": ["https://www.linkedin.com/company/‹›", "https://github.com/‹›"]
}
```

## WebSite (home)
```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://‹dominio›/#website",
  "url": "https://‹dominio›/",
  "name": "‹Nombre›",
  "publisher": { "@id": "https://‹dominio›/#organization" },
  "inLanguage": ["es", "en"]
}
```

## SoftwareApplication (producto de software)
```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "‹Producto›",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "‹Web, macOS, Windows›",
  "description": "‹Qué hace, para quién›",
  "url": "https://‹dominio›/‹ruta›/",
  "publisher": { "@id": "https://‹dominio›/#organization" }
}
```

## Service
```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "‹Servicio›",
  "serviceType": "‹Tipo›",
  "description": "‹Qué recibe el cliente›",
  "provider": { "@id": "https://‹dominio›/#organization" },
  "areaServed": ["MX", "‹otros países›"],
  "url": "https://‹dominio›/‹ruta›/"
}
```

## FAQPage (preguntas visibles en la página)
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "‹Pregunta tal como se ve›",
      "acceptedAnswer": { "@type": "Answer", "text": "‹Respuesta tal como se ve›" }
    }
  ]
}
```

## BreadcrumbList
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://‹dominio›/" },
    { "@type": "ListItem", "position": 2, "name": "‹Sección›", "item": "https://‹dominio›/‹seccion›/" },
    { "@type": "ListItem", "position": 3, "name": "‹Página actual›" }
  ]
}
```

## Article / BlogPosting
```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "‹Titular, ≤ 110 caracteres›",
  "description": "‹Resumen›",
  "image": "https://‹dominio›/‹imagen›.png",
  "datePublished": "‹AAAA-MM-DD›",
  "dateModified": "‹AAAA-MM-DD›",
  "author": { "@type": "Person", "name": "‹Autor›", "url": "https://‹dominio›/‹autor›/" },
  "publisher": { "@id": "https://‹dominio›/#organization" },
  "mainEntityOfPage": "https://‹dominio›/‹ruta›/",
  "inLanguage": "es"
}
```

## Event
```json
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "‹Evento›",
  "startDate": "‹AAAA-MM-DDTHH:MM-06:00›",
  "endDate": "‹AAAA-MM-DDTHH:MM-06:00›",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "eventStatus": "https://schema.org/EventScheduled",
  "location": {
    "@type": "Place",
    "name": "‹Sede›",
    "address": { "@type": "PostalAddress", "addressLocality": "‹Ciudad›", "addressCountry": "MX" }
  },
  "organizer": { "@id": "https://‹dominio›/#organization" }
}
```

## HowTo
Google dejó de mostrar el resultado enriquecido de HowTo en 2023. Úsalo solo si la página es de verdad un procedimiento paso a paso; el valor está en que los modelos lean los pasos en orden.
