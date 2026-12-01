def politique_standard ( cqi , ri ) :
    return ri # reactivite immediate ( scenario 2 : pas de defense )

def politique_cusum ( cqi , ri , bler_mesure , detecteur , rang_precedent ) :
    S , alerte = detecteur . mettre_a_jour ( cqi , bler_mesure ,
    mappage_bler_vers_cqi )
    rang = politique_rang ( cqi , ri , alerte , rang_precedent ) # listing 5.1
    return rang , S , alerte

def politique_fenetre ( ri , rang_precedent , alerte , fenetre , historique ) :
    return politique_rang_robuste ( ri , rang_precedent , alerte ,
    fenetre , historique ) # listing 6.6