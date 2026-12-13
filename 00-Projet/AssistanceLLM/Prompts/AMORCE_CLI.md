1. Lis /CARTE_DOCUMENTS.md à la racine, puis /01-Principes_Spécifications/VUE_EXIGENCES_LLM.md.  Respecte-les pendant toute la session.
    
2. Ne touche jamais aux vues générées (tables §4 des specs, vue_ancrages_tests.md,  vue_domaines.md, registry_tests.json) : elles sont régénérées par le hook.
    
3. registry_exigences.json se versionne à la main (--version vN) ; un échec de hook  se corrige à la source, jamais en contournant le hook.
    
4. Première tâche : ne modifie rien. Fais un état des lieux : statut git, version du registre, résultat d'un dry-run de 04-scripts/build_registry.py,  
    liste des ⚠️ éventuels. Présente-le-moi avant tout geste.