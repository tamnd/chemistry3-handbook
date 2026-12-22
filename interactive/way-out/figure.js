/* P1, chapter 8: the charge that pulls on one electron of an atom, against its distance from the nucleus, and the same after
   the loosest electron has left. The clouds come from the Go model sims/P1/shells in the bundle of P1. The colours are those of
   the chapter (figs/P1/_p1_08.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("way-out", (function () {
  var W = 420, H = 262, ION = "#0F6868", ATOM = "#B3471B", CLOUD = "#8FA3B0";
  var X0 = 34, X1 = 384, Y0 = 226, Y1 = 24, END = 500, PLACES = 251, HILL = 58;
  var SYMBOL = " H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split(" ");

  function need(x, what) {
    if (x === null) throw new Error("the bundle P1 refuses " + what);
    return x;
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(pm) { return X0 + (X1 - X0) * pm / END; }
  function line(cls, x1, y1, x2, y2) {
    return '<line class="' + cls + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function text(cls, x, y, s, anchor, style) {
    return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  /* The orbital of the chosen electron: its number in the list, and its row of six numbers in the atom and in the ion. */
  function choice(v) {
    var ion = need(chbSim.shells.rooms(v.z, v.z - 1), "the ion"), atom = need(chbSim.shells.rooms(v.z, v.z), "the atom");
    var i = Math.max(0, ion.length / 6 - v.k);
    return { i: i, atom: atom.slice(6 * i, 6 * i + 6), ion: ion.slice(6 * i, 6 * i + 6) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = choice(v);
      return { atom: c.atom[4], ion: c.ion[4], extra: c.ion[5] - c.atom[5], say: c.ion[4] - c.atom[4] < 0.05 ? "deep" : "shell" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var c = choice(v), name = c.ion[0] + "spd".charAt(c.ion[1]), i, most = 0, pts = [], a = [], b = [];
      var atom = need(chbSim.shells.left(v.z, v.z, c.i, END, PLACES), "the atom");
      var ion = need(chbSim.shells.left(v.z, v.z - 1, c.i, END, PLACES), "the ion");
      var cloud = need(chbSim.shells.cloud(v.z, v.z, c.i, END, PLACES), "the cloud");
      function Y(q) { return Y0 - (Y0 - Y1) * q / v.z; }
      function at(k) { return X(END * k / (PLACES - 1)); }

      /* where the electron is most of the time */
      for (i = 0; i < PLACES; i++) most = Math.max(most, cloud[i]);
      for (i = 0; i < PLACES; i++) pts.push(t.f2(at(i)) + "," + t.f2(Y0 - HILL * cloud[i] / most));
      out.push('<polygon fill-opacity="0.35" style="' + ink("fill", CLOUD) + '" points="' + t.f2(X0) + "," + Y0 + " " + pts.join(" ") + " " + t.f2(X1) + "," + Y0 + '"/>');

      /* the two charges and the gap between them */
      for (i = 0; i < PLACES; i++) { a.push(t.f2(at(i)) + "," + t.f2(Y(atom[i]))); b.push(t.f2(at(i)) + "," + t.f2(Y(ion[i]))); }
      out.push('<polygon fill-opacity="0.3" style="' + ink("fill", ION) + '" points="' + b.join(" ") + " " + a.slice().reverse().join(" ") + '"/>');
      out.push('<polyline points="' + b.join(" ") + '" fill="none" stroke-width="2" style="' + ink("stroke", ION) + '"/>');
      out.push('<polyline points="' + a.join(" ") + '" fill="none" stroke-width="2" stroke-dasharray="5 3" style="' + ink("stroke", ATOM) + '"/>');

      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      var step = v.z > 12 ? 4 : v.z > 6 ? 2 : 1;
      for (i = 0; i <= v.z; i += step) if (i === 0 || v.z - i >= step / 2) out.push(line("tick", X0 - 4, Y(i), X0, Y(i)), text("num", X0 - 7, Y(i) + 3.5, i, "end"));
      out.push(line("tick", X0 - 4, Y(v.z), X0, Y(v.z)), text("num", X0 - 7, Y(v.z) + 3.5, v.z, "end"));
      for (i = 0; i <= END; i += 100) out.push(line("tick", X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 16, i));
      out.push(text("num", (X0 + X1) / 2, Y0 + 31, vi ? "khoảng cách đến hạt nhân (pm)" : "distance from the nucleus (pm)"));
      out.push(text("num", X0 + 8, Y1 - 8, vi ? "điện tích hút electron " + name : "charge that pulls on an electron in " + name, "start"));
      var gap = Y(1) - Y(2), up = gap < 13 ? (13 - gap) / 2 : 0;
      out.push(text("num", X1 + 4, Y(2) + 3.5 - up, SYMBOL[v.z] + '<tspan dy="-4" font-size="75%">+</tspan>', "start", ink("fill", ION)));
      out.push(text("num", X1 + 4, Y(1) + 3.5 + up, SYMBOL[v.z], "start", ink("fill", ATOM)));
      out.push(text("num", X(230), Y1 + 34, vi ? "vùng xám: nơi thường gặp" : "grey: where the electron in " + name, "start"));
      out.push(text("num", X(230), Y1 + 48, vi ? "electron " + name + " của nguyên tử" : "of the atom is most of the time", "start"));
      return out.join("");
    },
  };
})());
