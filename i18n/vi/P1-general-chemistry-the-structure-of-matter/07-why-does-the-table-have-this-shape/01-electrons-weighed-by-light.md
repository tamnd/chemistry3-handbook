---
title: Cân electron bằng ánh sáng
source: content/P1-general-chemistry-the-structure-of-matter/07-why-does-the-table-have-this-shape/01-electrons-weighed-by-light.md
source_hash: 1ba4633e
translator: agent:vi-2026-12
reviewed_by: ""
---

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Một quả bóng nằm dưới đáy giếng, và bạn không thấy được giếng sâu bao nhiêu. Nhưng bạn có thể bắn quả bóng lên bằng một cái lò xo mà bạn biết rõ năng lượng, rồi đo xem khi qua miệng giếng nó còn chạy nhanh bao nhiêu. Bóng còn nhanh là giếng nông. Bóng còn chậm là nó đi lên từ rất sâu. Lấy năng lượng lò xo đã cho trừ đi phần còn lại ở miệng giếng, bạn được cái giá của đoạn đường đi lên. @fig:per-ball-in-a-well vẽ hai cái giếng như vậy.

::: figure fig:per-ball-in-a-well {fig=p1-07-ball-in-a-well width=1}
Cùng một cái lò xo trong hai cái giếng. Hai cột cao bằng nhau, vì lần nào lò xo cũng cho cùng một năng lượng. Cái giếng sâu lấy mất gần hết, nên quả bóng ra khỏi giếng rất chậm. Chỉ có hai cột là vẽ theo tỉ lệ.
:::

Ý của cả mục này chỉ có vậy, và @fig:per-pes-setup vẽ các bộ phận của máy đo. Cái giếng là nguyên tử, quả bóng là một electron của nó, và lò xo là một photon.

::: figure fig:per-pes-setup {fig=p1-07-pes-setup width=1}
Ánh sáng có một năng lượng duy nhất gặp chất khí loãng và làm bật electron ra. Hai bản cong tích điện bẻ cong đường đi của electron. Chỉ electron có tốc độ vừa đúng mới vòng được đến máy đếm. Một cái bơm giữ cho bên trong gần như rỗng, để không có gì cản đường. Không vẽ theo tỉ lệ.
:::

Một ngọn đèn chiếu ánh sáng vào chất khí, và mọi photon của đèn có cùng một năng lượng. Photon làm việc trọn gói, như bạn đã biết ở Chương 5: một nguyên tử nhận cả photon, và một electron rời đi. Electron bay giữa hai bản tích điện, và đường đi của nó bị bẻ cong. Nếu chậm, nó đập vào bản trong. Nếu nhanh, nó đập vào bản ngoài. Chỉ một tốc độ đi lọt. Hãy thay đổi điện tích trên hai bản từng chút một và đếm các electron đến nơi, bạn sẽ biết có bao nhiêu electron bật ra với tốc độ nào.

## Phần còn lại cho biết độ sâu {#sec:per-the-rest-tells}

Gọi $E_\mathrm{photon}$ là năng lượng của một photon và $E_\mathrm{k}$ là động năng của electron đã bật ra. Phần năng lượng bị thiếu đã dùng để kéo electron ra.

::: law law:per-photoelectron (Độ sâu của một electron) {evidence=lab:per-core-levels lean="none: một định luật rút ra từ thực nghiệm, một phép cân bằng năng lượng"}
Một photon làm bật một electron ra khỏi một nguyên tử đứng yên. Trước đó electron nằm ở độ sâu
$$ E_\mathrm{level} = E_\mathrm{photon} - E_\mathrm{k} $$ {#eq:per-photoelectron}
so với năng lượng của một electron tự do và đứng yên. Nguyên tử trở thành ion dương.
:::

Đây là định luật bảo toàn năng lượng, không có gì hơn. Ion nặng mang theo một phần năng lượng rất nhỏ, và ta bỏ qua phần ấy. Trong chương này, độ sâu là một số dương. Số lớn nghĩa là electron bị giữ chặt.

::: example ex:per-helium-lamp (Một ngọn đèn và một chất khí chưa biết)
Một ngọn đèn chứa helium phát ra ánh sáng có bước sóng $\lambda = \qty{58.43}{nm}$. Đó là vùng tử ngoại xa, và không khí nuốt mất ánh sáng này. Một photon của nó có năng lượng
$$ E_\mathrm{photon} = \frac{\const[6]{h} \times \const[6]{c}}{\lambda} = \qty{21.22}{eV}. $$
Ánh sáng chiếu vào một chất khí chưa biết, gồm các nguyên tử riêng lẻ. Các electron bật ra với $E_\mathrm{k} = \qty{5.46}{eV}$. Vậy chúng đã nằm ở độ sâu
$$ E_\mathrm{level} = E_\mathrm{photon} - E_\mathrm{k} = \qty{15.76}{eV}. $$
Hãy tìm con số này trong một bảng về các nguyên tố. Lấy electron đầu tiên của argon tốn 15,76 eV, và giá của mọi nguyên tố khác đều cách số ấy hơn 1 eV [@kramida2024]. Chất khí là argon. @fig:per-energy-sum vẽ các con số này thành hình.
:::

::: figure fig:per-energy-sum {fig=p1-07-energy-sum width=0.85}
Các con số của ví dụ, vẽ thành độ cao theo đúng tỉ lệ. Photon trả đủ cho đoạn đường lên đến vạch đứt, và phần trả thừa trở thành chuyển động.
:::

Bạn kiểm tra được định luật này mà không cần lí thuyết nào mới. Hãy lấy một ngọn đèn khác. Photon bây giờ lớn hơn, electron bật ra nhanh hơn, còn hiệu số thì vẫn phải là 15,76 eV. Kết quả đúng như vậy. Còn có một con đường thứ hai dẫn đến con số ấy mà không cần electron nào bay cả. Chương 5 đọc năng lượng của nguyên tử từ các vạch trong ánh sáng của nó, và các vạch dồn sát lại nhau ở đúng mức năng lượng mà electron được tự do. Giá trị 15,76 eV trong bảng lấy từ những vạch như thế. Hai con đường gặp nhau.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Nếu một electron nằm sâu hơn 21,22 eV thì sao? Photon của ngọn đèn này quá nhỏ đối với nó. Nó ở nguyên chỗ, và bạn không thấy gì về nó. Muốn chạm đến các electron nằm sâu, bạn cần tia X, có photon mang hàng trăm hay hàng nghìn electronvolt. Vậy khi máy im lặng, nó không nói "ở đây không có electron". Nó nói "với ngọn đèn này thì không thấy".

## Một đỉnh, một đỉnh, hai đỉnh {#sec:per-one-peak-two-peaks}

Hãy vẽ độ sâu về phía trái và số electron đếm được theo chiều đi lên. Hình ấy gọi là **phổ quang electron**. Mỗi nhóm electron có cùng độ sâu tạo thành một đỉnh. @fig:per-pes-hydrogen-helium bắt đầu với hai nguyên tử nhỏ nhất.

::: figure fig:per-pes-hydrogen-helium {fig=p1-07-pes-hydrogen-helium width=0.85}
Nguyên tử hydrogen và nguyên tử helium. Vị trí của các đỉnh là số đo [@kramida2024]. Bề rộng của đỉnh do chúng tôi vẽ, còn diện tích ứng với số electron. Mỗi bước dài trên trục là một phép nhân, không phải phép cộng: từ 5 đến 10 cũng xa bằng từ 50 đến 100.
:::

Hydrogen có một electron nên có một đỉnh, ở 13,6 eV. Bạn đã gặp con số này ở Chương 5. Helium có hai electron và cũng chỉ có một đỉnh. Đỉnh ấy lớn gấp đôi và nằm ở 24,6 eV. Hãy đọc chậm cả hai điều. Hai electron của helium nằm ở *cùng* một độ sâu, và lấy electron đầu tiên thì tốn hơn ở hydrogen, vì bây giờ hạt nhân có hai điện tích. Nhưng điện tích gấp đôi không làm năng lượng gấp đôi, vì 24,6 nhỏ hơn hai lần 13,6. Hai electron đẩy nhau, nên lấy đi một electron dễ hơn. Chương 8 đi tiếp từ ý này.

Bây giờ đến lithium, có ba electron. Theo bạn thì sẽ thấy gì? Một đỉnh lớn có ba electron, nằm sâu hơn cả đỉnh của helium? Hãy nói ra trước khi nhìn @fig:per-pes-lithium.

::: figure fig:per-pes-lithium {fig=p1-07-pes-lithium width=0.85}
<!-- chb:allow W006 the depth of a level is an energy in eV -->
Các nguyên tử lithium riêng lẻ trong một chất khí. Hai electron nằm sâu, còn electron thứ ba nằm sát miệng giếng.
:::

Có hai đỉnh. Hai electron nằm ở 64,4 eV, sâu hơn ở helium. Electron thứ ba chỉ tốn 5,4 eV, bằng khoảng một phần mười hai. Nó không tìm được chỗ bên cạnh hai electron kia. Nếu dưới đó còn chỗ thì nó đã không ở trên này, vì một electron rơi xuống chỗ thấp hơn sẽ phát phần năng lượng thừa ra thành ánh sáng, và chẳng có gì giữ nó lại.

<!-- chb:allow W006 the depth of a level is an energy in eV -->
Đây là manh mối đầu tiên của chương, và là một manh mối lớn. *Hai electron là đầy một chỗ, và electron thứ ba phải đi nơi khác.* Tên ghi trên các đỉnh chính là tên các orbital của Chương 6, gồm một con số và một chữ cái: cặp electron nằm sâu ở trong 1s, còn electron cuối ở trong 2s.

Đây cũng là nửa đầu của câu trả lời cho ba kim loại trên mặt nước. Thứ mà nước lấy đi của lithium là electron ở 2s, electron rẻ. Cặp electron ở 1s vẫn ở lại với hạt nhân.

::: misconception mis:per-one-price (Mọi electron của nguyên tử đều bị giữ chặt như nhau)
*"Năng lượng ion hoá của lithium là 5,4 eV, vậy 5,4 eV là năng lượng để làm bật một electron của lithium."* Con số ấy chỉ thuộc về một trong ba electron, electron rẻ nhất. Hai electron kia tốn 64,4 eV mỗi electron, nếu nó là electron bị lấy đi đầu tiên, như @sec:per-one-peak-two-peaks cho thấy. Khi gặp một bảng chỉ có một số cho mỗi nguyên tố, hãy hỏi số ấy nói về electron nào. Gần như lúc nào đó cũng là electron dễ lấy nhất.
:::

::: check chk:electrons-weighed-by-light
<!-- chb:allow W006 the depth of a level is an energy in eV -->
1. Một photon 40,8 eV làm bật ra một electron của helium, vốn nằm ở độ sâu 24,6 eV. Động năng của electron ấy là bao nhiêu?
2. Bạn chiếu vào khí helium một ngọn đèn có photon 21,2 eV. Bạn thấy gì?
3. Trong phổ của lithium có một đỉnh lớn gấp đôi đỉnh kia. Đó là đỉnh nào, và vì sao?
4. Một người bạn dùng ngọn đèn mạnh hơn nhưng cùng màu, mỗi giây phát ra số photon gấp đôi. Trong phổ, điều gì thay đổi và điều gì không?
5. Electron 2s của lithium nằm ở độ sâu 5,392 eV. Đổi ra kJ/mol thì được bao nhiêu, nếu 1 eV cho mỗi nguyên tử là 96,485 kJ/mol?
:::
