import React from "react";

export default function Tooltip({ city, position }) {
  const style = {
    position: "fixed",
    left: position.x + 10, // 偏移一下，不擋住游標
    top: position.y + 10,
    background: "white",
    border: "1px solid gray",
    padding: "4px 8px",
    borderRadius: "4px",
    pointerEvents: "none",
    zIndex: 1000,
  };

  return <div style={style}>{city}</div>;
}
