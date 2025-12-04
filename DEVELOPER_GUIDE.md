# Guide Développeur - CRM Digital Deal Room

## Vue d'ensemble Technique
Ce module étend le modèle `crm.lead` pour y ajouter des capacités de publication web. Il utilise le framework Website d'Odoo (QWeb) pour le rendu frontend et un système de token pour l'accès sans authentification utilisateur.

## Architecture

### Modèle de Données (`crm.lead`)
Le modèle `crm.lead` est étendu avec :
- `room_content` (Html) : Contenu riche de la page.
- `room_access_token` (Char) : UUID unique généré à la publication. Sert de clé d'authentification.
- `is_room_published` (Boolean) : Flag de visibilité.

Méthodes clés :
- `action_publish_room()` : Génère le token et active la publication.
- `_get_deal_room_quotation()` : Récupère le dernier devis pertinent (draft/sent) pour l'affichage frontend.

### Contrôleur (`DealRoomController`)
- **Route** : `/deal-room/<model("crm.lead"):lead>` (GET)
  - Affiche la page principale.
- **Route** : `/deal-room/counter-proposal` (POST)
  - Traite la soumission du formulaire de contre-proposition.
  - Poste un message (`mail.mt_note`) sur le lead avec le montant et le message du client.
  - Redirige vers la page principale avec un paramètre `message_sent=1`.

**Sécurité** :
- Vérifie `lead.is_room_published`.
- Vérifie que le paramètre URL/Form `token` correspond à `lead.room_access_token`.
- Renvoie 403/404 si invalide.

### Vues & Templates
- **Backend** : `crm_lead_views.xml` étend le formulaire CRM pour ajouter l'onglet et les boutons.
- **Frontend** : `deal_room_templates.xml` définit la page `deal_room_page`.
  - Hérite de `website.layout`.
  - Inclut une modale Bootstrap pour la contre-proposition.
  - Affiche dynamiquement le bouton "Validate Offer" si un devis est présent.

## Extension et Personnalisation

### Modifier le Design
Pour changer l'apparence de la Deal Room, héritez du template `crm_digital_deal_room.deal_room_page` :

```xml
<template id="my_custom_deal_room" inherit_id="crm_digital_deal_room.deal_room_page">
    <xpath expr="//div[@class='o_deal_room_content']" position="after">
        <div class="my-custom-footer">
            <!-- Votre contenu -->
        </div>
    </xpath>
</template>
```

### Ajouter des Données au Contrôleur
Pour passer plus de données au template (ex: documents liés, historique), surchargez le contrôleur :

```python
from odoo.addons.crm_digital_deal_room.controllers.main import DealRoomController

class MyDealRoomController(DealRoomController):
    def deal_room_page(self, lead, token=None, **kwargs):
        response = super().deal_room_page(lead, token=token, **kwargs)
        # Ajouter des variables au contexte de rendu
        response.qcontext['my_extra_data'] = "Hello World"
        return response
```

## Sécurité
- L'accès repose sur la confidentialité du Token (UUID).
- Les URLs sont prédictibles (ID) mais protégées par le Token.
- Aucune donnée sensible autre que celles explicitement affichées n'est exposée.
