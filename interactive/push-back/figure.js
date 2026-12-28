/* P2, chapter 12: the cell of zinc and copper against a source. The arrows shrink, vanish and turn round. */
chbFigure("push-back", (function () {
  var W = 420, H = 270, TEAL = "#0F6868", F = 96485.33212, ZN = "#6E8CAA", CU = "#A85F3E";

  function text(cls, x, y, s, anchor) {
    return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, w) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + w + '"/>';
  }
  // an arrow of the signed length d with its middle at x
  function arrow(x, y, d, colour) {
    var s = d < 0 ? -1 : 1, e = x + d / 2;
    if (Math.abs(d) < 1) return "";
    return line(x - d / 2, y, e, y, colour, 2) + '<polygon points="' + (e + 7 * s).toFixed(1) + "," + y + " " + e.toFixed(1) + "," + (y - 4.5) + " " + e.toFixed(1) + "," + (y + 4.5) + '" fill="' + colour + '"/>';
  }
  function ion(x, y, name, fill, ink) {
    return '<circle cx="' + x + '" cy="' + y + '" r="17" fill="' + fill + '" stroke="currentColor" stroke-width="0.8"/>' +
      '<text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="11" fill="' + ink + '">' + name + '<tspan dy="-4" font-size="8">2+</tspan></text>';
  }
  function rect(x, y, w, h, fill) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" stroke="currentColor" stroke-width="0.8"/>';
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round((1.10 - v.volt) / 10 * 1e6) / 1e3;                        // mA
      return { current: i + 0, copper: Math.round(63.546 * i * 3600 / (2 * F) * 10) / 10 + 0,
        say: v.volt < 0.001 ? "wire" : i > 0.5 ? "slower" : i < -0.5 ? "back" : "still" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", d = m.current * 0.42, grow = m.copper * 0.03, out = [], c = "currentColor";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the two halves of the tank, the wall between them
      out.push('<rect x="50" y="130" width="160" height="110" fill="#8A93A0" fill-opacity="0.12"/>', '<rect x="210" y="130" width="160" height="110" fill="#1F6FB8" fill-opacity="0.35"/>');
      out.push('<path d="M50 112V240H370V112" fill="none" stroke="currentColor" stroke-width="1.6"/>', '<line x1="210" y1="120" x2="210" y2="240" stroke="currentColor" stroke-width="2.5" stroke-dasharray="5 4"/>');
      // the strips: the thickness shows what one hour does, enlarged
      out.push(rect(78 + grow / 2, 92, 16 - grow, 132, ZN), rect(326 - grow / 2, 92, 16 + grow, 132, CU));
      // the wire and the source
      out.push('<path d="M86 92V50H' + (v.volt > 0 ? "204M216 50" : "210M210 50") + 'H334V92" fill="none" stroke="currentColor" stroke-width="1.4"/>');
      if (v.volt > 0) out.push(line(204, 42, 204, 58, c, 4), line(216, 34, 216, 66, c, 1.6), text("lab", 196, 34, "\u2212"), text("lab", 226, 34, "+"), text("num", 210, 84, v.volt.toFixed(2) + " V"));
      else out.push(text("num", 210, 74, vi ? "dây dẫn" : "a wire"));
      out.push(arrow(142, 34, d, TEAL), arrow(278, 34, d, TEAL));
      [128, 156, 264, 292].forEach(function (x) { out.push('<circle cx="' + x + '" cy="50" r="6" fill="' + TEAL + '"/>', line(x - 3, 50, x + 3, 50, "#fff", 1.4)); });
      // the ions
      out.push(ion(150, 176, "Zn", "#C9CFD8", "#1B1F24"), ion(270, 176, "Cu", CU, "#fff"));
      out.push(arrow(150, 210, d, c), arrow(270, 210, d, c));
      out.push(text("lab", 86, 260, vi ? "kẽm" : "zinc"), text("lab", 334, 260, vi ? "đồng" : "copper"));
      return decimals(out.join(""), t);
    },
  };
})());
