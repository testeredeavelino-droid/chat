        const map = L.map('mapid').setView([-8.838333, 13.234444], 13);

        // Estilo CartoDB Positron (Similar ao Google Maps)
        L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png', {
            attribution: '© <a href="https://www.openstreetmap.org/copyright">OSM</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
            subdomains: 'abcd',
            maxZoom: 20
        }).addTo(map);

        // =======================================================
        // NOVO: IMPLEMENTAÇÃO DA BARRA DE PESQUISA (GEOCODING)
        // =======================================================
        L.Control.geocoder({
            defaultMarkGeocode: true,
            placeholder: "Digite um endereço...",
            errorMessage: "Localização não encontrada.",
            geocoder: L.Control.Geocoder.nominatim()
        }).on('markgeocode', function(e) {
            // Limpa os marcadores anteriores das lojas (opcional, mas recomendado)
            map.eachLayer(function(layer) {
                if (layer instanceof L.Marker && layer !== e.target._geocodeMarker) {
                    map.removeLayer(layer);
                }
            });
            
            const searchedLat = e.geocode.center.lat;
            const searchedLon = e.geocode.center.lng;

            // Chama a função de busca com as novas coordenadas
            buscarLojasProximas(searchedLat, searchedLon);

        }).addTo(map);

        // =======================================================
        // FUNÇÕES EXISTENTES
        // =======================================================
        
        // (Suas funções onLocationFound, onLocationError, buscarLojasProximas e adicionarMarcadoresLojas)

        // 1. Solicita a localização do usuário ao navegador
        map.locate({ setView: true, maxZoom: 16, enableHighAccuracy: true });

        // Manipulador de Sucesso (Localização Encontrada)
        function onLocationFound(e) {
            // ... (código para adicionar círculo e marcador do usuário) ...
            const userLat = e.latlng.lat;
            const userLon = e.latlng.lng;
            const radius = e.accuracy;

            L.circle([userLat, userLon], radius, { color: 'blue', fillColor: '#0070ff', fillOpacity: 0.2 }).addTo(map);
            L.marker([userLat, userLon], { title: "Você Aqui" }).addTo(map).bindPopup("Sua Localização Atual").openPopup();
            
            buscarLojasProximas(userLat, userLon);
        }

        // Manipulador de Erro
        function onLocationError(e) {
            console.error("Erro de Geolocalização:", e.message);
            alert("Não foi possível detectar sua localização. Use a barra de pesquisa ou centramos na área padrão.");
            map.setView([-8.838333, 13.234444], 13); 
        }

        map.on('locationfound', onLocationFound);
        map.on('locationerror', onLocationError);
        
        // Simulação da busca de lojas
        function buscarLojasProximas(lat, lon) {
            // Limpa todos os marcadores de lojas existentes antes de adicionar novos
            map.eachLayer(function(layer) {
                if (layer instanceof L.Marker && layer.options.title !== "Você Aqui") {
                    map.removeLayer(layer);
                }
            });

            // Geração de dados fictícios próximos ao ponto (lat, lon)
            const lojasFicticias = [
                { nome: "Loja Central", lat: lat + 0.009, lon: lon + 0.009 }, 
                { nome: "Filial Express", lat: lat - 0.022, lon: lon - 0.015 },
                { nome: "Ponto de Retirada", lat: lat, lon: lon + 0.004 }
            ];
            adicionarMarcadoresLojas(lojasFicticias);
        }

        // Adiciona os marcadores das lojas
        function adicionarMarcadoresLojas(lojas) {
            lojas.forEach(loja => {
                L.marker([loja.lat, loja.lon])
                .addTo(map)
                .bindPopup(`<b>${loja.nome}</b><br>Ver produtos e horários.`)
            });
        }
