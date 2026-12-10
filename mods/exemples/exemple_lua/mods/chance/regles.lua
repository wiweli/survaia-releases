-- Mod d'exemple « Bonne fortune » : règles en Lua pour Survaïa.
-- Le script tourne chez l'hôte seulement, dans un bac à sable : pas de
-- fichiers, pas de réseau, pas de Godot, et 20 ms au plus par événement.
-- Documentation : outils/mods/LUA.md

local pierres = {}  -- joueur -> pierres minées depuis le dernier cadeau

survaia.quand("demarrage", function()
	survaia.journal("Bonne fortune est prêt (" .. #survaia.objets() .. " objets dans le jeu).")
end)

survaia.quand("nouveau_jour", function(e)
	if e.jour % 3 == 0 then
		survaia.message("Jour " .. e.jour .. " : la chance sourit aux chasseurs aujourd'hui.")
	end
end)

-- Toutes les 10 pierres minées, un charbon en cadeau.
survaia.quand("action", function(e)
	if e.type ~= "miner" or e.objet ~= "pierre" then
		return
	end
	pierres[e.joueur] = (pierres[e.joueur] or 0) + e.nombre
	if pierres[e.joueur] >= 10 then
		pierres[e.joueur] = pierres[e.joueur] - 10
		survaia.donner(e.joueur, "charbon", 1)
		survaia.message("10 pierres : un charbon pour toi !", e.joueur)
	end
end)

-- Une chasse sur quatre donne une viande de plus.
survaia.quand("chasse", function(e)
	if math.random(4) == 1 and e.butin.viande then
		local butin = {}
		for objet, nombre in pairs(e.butin) do
			butin[objet] = nombre
		end
		butin.viande = butin.viande + 1
		local viande = survaia.objet("viande")
		survaia.message("Belle prise : une " .. string.lower(viande.nom) .. " de plus.", e.joueur)
		return butin
	end
end)
