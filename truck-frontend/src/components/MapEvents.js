import { useMapEvents } from "react-leaflet";

/**
 * A dedicated component to handle map events like clicks.
 * This component doesn't render anything itself.
 * It uses a hook from react-leaflet to listen for events on the parent MapContainer.
 */
function MapEvents({ onMapClick }) {
  useMapEvents({
    click: (e) => {
      onMapClick(e.latlng);
    },
  });

  return null;
}

export default MapEvents;