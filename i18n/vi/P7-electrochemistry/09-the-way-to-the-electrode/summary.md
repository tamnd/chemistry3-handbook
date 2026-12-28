---
title: Tóm tắt
source: content/P7-electrochemistry/09-the-way-to-the-electrode/summary.md
source_hash: d0ec9bed
translator: agent:vi-2026-12
reviewed_by: ""
---

Kim loại dùng hết chất phản ứng ở cạnh nó, và những hạt mới phải đến. Không có trường và không có dòng chảy thì chúng tự đi, và việc tự đi cho một căn bậc hai của thời gian. Một dòng chảy làm vùng vơi ngừng rộng ra, và khi ấy dòng điện có một cái trần. @fig:way-summary-map vẽ cả con đường.

::: figure fig:way-summary-map {fig=p7-09-summary-map width=1}
Từ ba cách đi đến một cái trần. Các khung đậm là hai định luật bạn sẽ dùng nhiều nhất.
:::

1. Chất phản ứng đến điện cực bằng cách tự đi, bị một trường kéo, hoặc trôi theo chất lỏng. Đoạn cuối của đường lúc nào cũng là tự đi.
2. Nhiều muối thêm vào thì muối gánh lấy trường. Khi ấy chỉ còn tự đi và trôi theo dòng.
3. Trong dãy hộp, mỗi hộp trở thành trung bình của hai hộp bên cạnh. Từ phép đếm này có hai định luật Fick (@law:way-fick-one, @law:way-fick-two).
4. Đường nồng độ cong lên thì đầy thêm, cong xuống thì vơi đi, còn thẳng thì đứng yên.
5. Sau một bước nhảy trong chất lỏng đứng yên, vùng vơi giữ hình dạng và chỉ giãn ra. Bề dày của nó là $\delta = \sqrt{\pi Dt}$.
6. Dòng điện giảm theo một chia căn bậc hai của thời gian (@law:way-cottrell). Điện tích tăng theo căn bậc hai ấy.
7. Dòng chảy đặt điểm dừng cho vùng vơi. Khi ấy mật độ dòng điện nhiều nhất là $zFDc^*/\delta$, dù điện áp là bao nhiêu (@def:way-limiting-current).
8. Một cái đĩa quay lần nào cũng tạo ra cùng một lớp. Tốc độ gấp bốn thì giới hạn gấp hai (@law:way-rotating-disc).
9. Lần đợi để bước qua và lần đợi trên đường cộng lại @eq:way-two-waits. Khuấy chỉ rút ngắn lần đợi thứ hai.
10. Một đĩa tí hon thu gom từ mọi phía. Dòng điện của nó sớm đứng yên, ngay cả trong chất lỏng đứng yên.
11. Thiếu chất phản ứng ở kim loại thì tốn điện áp: 18 mV ở một nửa giới hạn với một electron, và ở chính giới hạn thì tốn vô hạn.
12. Trong số liệu thật, căn bậc hai có thể đến muộn và về sớm. Hãy nhìn số mũ giữa các điểm kề nhau, và hỏi xem ở lúc ấy định luật có được phép đúng không.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $J = -D\,\partial c/\partial x$ | @eq:way-fick-one | không có trường, không có dòng chảy, dung dịch loãng |
| $\partial c/\partial t = D\,\partial^2c/\partial x^2$ | @eq:way-fick-two | như trên, và chỗ nào cũng cùng một $D$ |
| $j = zFc^*\sqrt{D/(\pi t)}$ | @eq:way-cottrell | phẳng, đứng yên, nhiều muối thêm vào, ở kim loại đã vơi hết |
| $Q = 2jt$ | @eq:way-charge | như trên, tính từ lúc đầu |
| $j_\mathrm{lim} = zFDc^*/\delta$ | @eq:way-limit | trạng thái dừng, có lớp đứng yên |
| $j_\mathrm{lim} = 0{,}620\,zFD^{2/3}\nu_\mathrm{k}^{-1/6}\omega^{1/2}c^*$ | @eq:way-levich | đĩa nhẵn, không có xoáy, đơn vị SI |
| $1/j = 1/j_\mathrm{k} + 1/j_\mathrm{lim}$ | @eq:way-two-waits | xa trạng thái nghỉ, $j$ tỉ lệ với $c$ ở kim loại |
| $j = zFDc^*(1/\sqrt{\pi Dt} + 1/r_0)$ | @eq:way-sphere | một quả cầu trong nhiều chất lỏng đứng yên |
| $\eta = \frac{RT}{zF}\ln(1 - \lvert j\rvert/j_\mathrm{lim})$ | @eq:way-lack | bước qua nhanh, ion bám vào kim loại |
| $t = L^2/(5{,}3\,D)$ | @eq:way-back-side | thiếu một phần trăm, mặt sau kín |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $J$ | dòng hạt (thông lượng), mol/(m² s) | @sec:way-walk-pull-flow |
| $D$ | hệ số khuếch tán, m²/s | @sec:way-count-to-law |
| $c^*$, $c_\mathrm{s}$ | nồng độ ở xa và ở kim loại, mol/m³ | @sec:way-ceiling |
| $\delta$ | bề dày của lớp khuếch tán, m | @sec:way-layer |
| $j_\mathrm{lim}$, $j_\mathrm{k}$ | mật độ dòng điện của đường đi và của việc bước qua, A/m² | @sec:way-two-in-a-row |
| $\omega$ | tốc độ của đĩa, số radian trong một giây | @sec:way-disc |
| $\nu_\mathrm{k}$ | độ nhớt chia cho khối lượng riêng, m²/s | @sec:way-disc |
| $m$ | số mũ của thời gian giữa hai điểm, không có đơn vị | @sec:way-power |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| $D$ của một ion hay phân tử nhỏ trong nước | khoảng 10⁻⁹ m²/s |
| lớp khuếch tán sau 1 s trong chất lỏng đứng yên | khoảng 50 µm |
| dòng điện lúc ấy, 1 mmol/L, một electron | khoảng 0,15 mA/cm² |
| lớp đứng yên trong nước không ai khuấy | vài phần mười milimét |
| lớp đứng yên ở một đĩa quay 900 vòng mỗi phút | khoảng 15 µm |
| điện áp của sự thiếu hụt ở 90 phần trăm giới hạn, một electron | 59 mV |
| oxygen của không khí tan trong nước, đi qua 0,5 mm | khoảng 40 µA/cm² |

## Gập sách lại

1. Vẽ đường nồng độ cạnh một kim loại, một giây và bốn giây sau bước nhảy, cùng cả hai tiếp tuyến.
2. Tìm ra định luật Fick thứ nhất từ một phép đếm ở một ranh giới, không nhìn sách.
3. Một dòng điện quá nhỏ. Bạn có một cái thìa và một núm vặn điện áp. Bạn làm hai phép thử nào, và mỗi câu trả lời cho bạn biết gì?
4. Nói trong hai câu vì sao trong nước được khuấy thì lớp không dày thêm.
5. Một đường thẳng trên hai trục chia theo luỹ thừa của mười có độ dốc −0,5. Bạn hỏi gì trước khi viết chữ "khuếch tán" bên cạnh nó?
