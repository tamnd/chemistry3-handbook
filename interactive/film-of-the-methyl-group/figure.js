/* I3, chapter 8: the way back of the acetyl complex, seen from above; see figure.yaml. */
chbFigure("film-of-the-methyl-group", (function () {
  var W = 460, H = 330, O = [230, 160], R = 108, MARK = "#BE123C", GROUP = "#B45309", GRAY = "#64748B", HOLE = "#0E7490";
  var AT = [[0, -1], [1, 0], [0, 1], [-1, 0]].map(function (d) { return [O[0] + 1.25 * R * d[0], O[1] + R * d[1]]; });
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(p, s, extra) { return '<text class="num" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 5).toFixed(1) + '" text-anchor="middle"' + (extra || "") + ">" + s + "</text>"; }
  function line(p, q) { return '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke-width="2.5" ' + ink("stroke", GRAY) + "/>"; }
  function chip(p, s, hex, strong, dash) {
    var w = Math.max(44, 9.5 * s.replace(/\u2080|\u2083|\u00b9|\u00b3/g, "").length + 16);
    return '<rect x="' + (p[0] - w / 2).toFixed(1) + '" y="' + (p[1] - 15).toFixed(1) + '" width="' + w.toFixed(1) + '" height="30" rx="6" stroke-width="' + (strong ? 3 : 1.6) + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + ' fill="var(--paper, #fff)" ' + ink("stroke", hex) + "/>" + text(p, s, strong ? ' font-weight="700"' : "");
  }
  function mid(p, q, u) { return [p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gone = v.step > 1 && v.place === 1, walk = v.story === 1, say, share = 100;
      if (v.step > 1) share = v.place % 2 ? 25 : 50;   // places 2 and 4 are mirror images of each other
      if (v.step === 1) say = "start";
      else if (v.step === 2) say = gone ? "hole-mark" : "hole";
      else if (v.step === 3) say = walk ? "walks" : "moves";
      else {
        say = gone ? "none" : walk && v.place === 3 ? "trans" : "cis";
        share = say === "cis" ? (walk ? 50 : 75) : 25;
      }
      return { marks: gone ? 0 : 1, share: share, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', hole = AT[v.place - 1], walk = v.story === 1, k, p;
      out += '<path d="M' + AT.map(function (q) { return q.join(" "); }).join("L") + 'Z" fill="none" stroke-width="1" ' + ink("stroke", GRAY) + "/>";
      for (k = 0; k < 4; k++) if (v.step === 1 || v.step === 4 || k !== v.place - 1) out += line(O, AT[k]);
      for (k = 0; k < 4; k++) {
        p = AT[k];
        if (k === v.place - 1 && v.step > 1) continue;
        out += chip(p, k === 0 ? "\u00b9\u00b3CO" : "CO", k === 0 ? MARK : GRAY, k === 0);
      }
      if (v.step === 2 || v.step === 3) out += chip(hole, vi ? "tr\u1ed1ng" : "empty", HOLE, false, true);
      if (v.step < 3) out += chip(O, "COCH\u2083", GROUP);
      if (v.step === 3) out += walk ? chip(O, "CO", GRAY) + chip(mid(O, hole, 0.5), "CH\u2083", GROUP) : chip(O, "CH\u2083", GROUP) + chip(mid(O, hole, 0.5), "CO", GRAY);
      if (v.step === 4) out += walk ? chip(O, "CO", GRAY) + chip(hole, "CH\u2083", GROUP) : chip(O, "CH\u2083", GROUP) + chip(hole, "CO", GRAY);
      [[40, -2], [0, -34], [40, 2], [0, -34]].forEach(function (d, i) { out += text([AT[i][0] + (d[0] ? 58 : 0), AT[i][1] + (d[0] ? 0 : d[1])], String(i + 1)); });
      return out + text([O[0], H - 14], vi ? "nh\u00ecn t\u1eeb tr\u00ean, kim lo\u1ea1i n\u1eb1m d\u01b0\u1edbi ch\u1ed7 gi\u1eefa" : "seen from above, the metal lies under the middle");
    },
  };
})());
