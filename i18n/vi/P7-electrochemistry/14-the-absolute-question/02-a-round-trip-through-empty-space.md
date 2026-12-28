---
title: Một chuyến đi vòng qua khoảng trống không
source: content/P7-electrochemistry/14-the-absolute-question/02-a-round-trip-through-empty-space.md
source_hash: 4cfca34f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ánh sáng đã cho một kim loại trong khoảng trống không con số của riêng nó. Đầu thứ hai của con số ấy là một electron đứng yên, ở ngay bên ngoài. Hãy lấy chính đầu ấy cho một điện cực đứng trong nước.

## Đầu kia {#sec:abs-the-other-end}

::: definition def:abs-absolute-potential (Thế điện cực tuyệt đối) {lean="none: một định nghĩa"}
**Thế điện cực tuyệt đối** của một điện cực là công cần để đưa một electron từ điện cực ra đứng yên ngay bên ngoài khối nước mà điện cực đứng trong đó, chia cho điện tích nguyên tố $e$. Với điện cực hydrogen chuẩn, ta viết $E_\mathrm{abs}$.
:::

Công tính bằng electronvolt và điện thế tính bằng vôn có cùng một con số. Nếu một electron phải trả 4,44 eV để đi ra thì thế tuyệt đối là 4,44 V. Đó là nghĩa mà phần lớn các bài báo ngày nay dùng [@wikipediaabsoluteelectrode2026].

::: figure fig:abs-empty-space-as-the-other-end {fig=p7-14-empty-space-as-the-other-end width=1}
Một định nghĩa, ba góc nhìn. Bên trái: điện cực trong nước của nó, và chỗ mà electron chờ. Ở giữa: con đường của electron trên giấy, ra khỏi dây dẫn và đến một chỗ ngay bên ngoài nước. Bên phải: hai mức, và công nằm giữa chúng.
:::

Hãy đọc lại định nghĩa ấy, thật chậm. Nó có *hai* đầu. Một đầu là điện cực. Đầu kia là một electron đứng yên, và không phải ở đâu cũng được, mà ở ngay bên ngoài *khối nước này*. Vậy "tuyệt đối" không có nghĩa là "không có đầu thứ hai". Nó có nghĩa là đầu thứ hai không phải một điện cực.

Trong thí nghiệm, không ai kéo electron xuyên qua nước cả. Ở trong nước nó sẽ phản ứng ngay. Ta chỉ cần hiệu giữa hai trạng thái, và với việc ấy thì đi đường nào cũng được (@def:zer-state-function).

## Ba bước và một phép cộng {#sec:abs-three-steps}

Lúc nghỉ, điện cực hydrogen không quan tâm các thứ của nó nằm ở phía nào:
$$ \ce{1/2 H2(g)} \;\rightleftharpoons\; \ce{H+}(\text{trong nước}) + \ce{e-}(\text{trong platinum}). $$ {#eq:abs-at-rest}
Năng lượng Gibbs của hai phía bằng nhau. Vậy cái giá để đi từ platinum ra bên ngoài chính là cái giá để đi từ $\ce{1/2 H2}$ đến một proton ở trong nước và một electron ở bên ngoài. Và với đoạn này, ta biết một đường vòng dài.

::: figure fig:abs-round-trip {fig=p7-14-round-trip width=1}
Chuyến đi vòng cho một mol. Tách khí ra, giật electron ra rồi để nó chờ ở bên ngoài, đưa proton vào nước. Phần còn lại là công để đi từ platinum ra bên ngoài. Bước thứ ba dùng giá trị có tính cả lớp da của nước [@jinnouchi2025].
:::

::: derivation der:abs-cycle (Thế tuyệt đối từ ba năng lượng) {lean="none: một phép cộng trên một đường khép kín"}
*Bắt đầu* với nửa mol khí hydrogen ở 1 bar và 25 °C.

*Tách nó ra.* Một mol nguyên tử có $\Delta_\mathrm{f}G(\ce{H(g)}) = \qty{203.3}{kJ/mol}$ [@wagman1968].

*Giật electron ra.* Bước này tốn năng lượng ion hoá, 13,5984 eV [@sansonetti2005], tức 1312,0 kJ/mol. Trên đó còn thêm một khoản nhỏ. Electron trong nguyên tử có thể mang spin theo hai cách, còn proton trần ở lại thì không có electron nào. Vì vậy một mol nguyên tử mất entropy $R\ln 2$, và khoản này tốn $RT\ln 2 = \qty{1.7}{kJ/mol}$. Tổng là $\Delta_\mathrm{ion}G = \qty{1313.8}{kJ/mol}$.

*Để electron chờ.* Theo quy tắc của chúng ta, nó đứng yên ở ngay bên ngoài nước. Một electron đơn độc đứng yên thì không có năng lượng và không có entropy.

*Đưa proton vào nước.* Nó đi từ ngay bên ngoài, qua lớp da, vào nước có 1 mol/L axit. Hãy gọi độ biến thiên này là $\alpha$. Nó lớn và âm.

*Khép kín đường đi.* Lúc nghỉ, điện cực không ưa phía nào hơn @eq:abs-at-rest, nên electron trong platinum phải trả toàn bộ tổng ấy để đi ra:
$$ E_\mathrm{abs} = \frac{\Delta_\mathrm{f}G(\ce{H(g)}) + \Delta_\mathrm{ion}G + \alpha}{F}. $$ {#eq:abs-cycle}

*Thử đơn vị.* J/mol chia cho C/mol là J/C, và đó là một vôn.
:::

::: figure fig:abs-walk-the-trip {fig=p7-14-walk-the-trip width=1}
Tổng sau mỗi bước, cho hai giá trị của bước cuối. Nó leo lên 1517 kJ/mol, cao hơn mọi năng lượng của một liên kết hoá học, rồi quay xuống và còn lại chừng 420. Hai kết quả chênh nhau 0,17 V trông gần như một trên thang này.
:::

::: example ex:abs-round-trip (Hai giá trị cho bước cuối)
*Với* $\alpha = \qty{-11.28}{eV}$, tức $-1088{,}4$ kJ/mol [@jinnouchi2025]:
$$ \qty{203.3}{} + \qty{1313.8}{} - \qty{1088.4}{} = \qty{428.7}{kJ/mol}, \qquad \frac{\qty{428700}{}}{\qty{96485}{}} = \qty{4.44}{V}. $$

*Với* −1104,5 kJ/mol [@stroh2026]:
$$ \qty{203.3}{} + \qty{1313.8}{} - \qty{1104.5}{} = \qty{412.5}{kJ/mol}, \qquad \frac{\qty{412500}{}}{\qty{96485}{}} = \qty{4.28}{V}. $$

*Nhìn vào độ lớn.* Hai số hạng đầu như nhau ở cả hai dòng, và người ta biết chúng rất rõ. Toàn bộ cuộc tranh cãi về 0,17 V nằm ở số hạng cuối, và ở đó nó là 1,5 phần trăm.
:::

## Một ion đi vào nước {#sec:abs-one-ion-alone}

::: figure fig:abs-hydration-is-the-largest {fig=p7-14-hydration-is-the-largest width=1}
Các số hạng của tổng, vẽ thành thanh, và phần còn lại. Hai số hạng lớn gần như triệt tiêu nhau. Vạch nhỏ xíu ở thanh thứ ba là độ không đảm bảo 8 kJ/mol của nó [@stroh2026], và vạch ấy bằng một phần năm mươi của phần còn lại.
:::

Hơn một nghìn kilôjun cho một mol proton rơi vào nước! Ngay cả liên kết ba của một mol nitrogen cũng tốn ít hơn thế để tách ra. Proton là một điện tích gần như không có kích thước, nên các phân tử nước đến sát nó, và chúng giữ nó bằng liên kết chứ không chỉ từ xa.

::: figure fig:abs-one-ion-into-water {fig=p7-14-one-ion-into-water width=1}
Một proton nhận được nước của nó. Ở bên ngoài, gần nó không có gì. Ở bên trong, nó bám vào một phân tử, và phân tử này giữ thêm ba phân tử nữa. Các con số là cho một mol. Hình phác của một khoảnh khắc; các nhóm thật thay đổi luôn luôn.
:::

Làm sao đo được con số này? Bạn không thể lấy một bình proton rồi rót vào nước. Một nanomol proton không có ion đi kèm, đặt trên một quả cầu bán kính 1 cm, sẽ có 87 triệu vôn. Ion luôn luôn đến theo cặp với điện tích trái dấu. Vì thế bạn đo được năng lượng mà $\ce{H+}$ *và* $\ce{Cl-}$ *cùng nhau* nhận được. Với cặp này, nó là 1409 kJ/mol, và không ai tranh cãi về nó (@exr:abs-split-a-salt). Chia nó cho hai ion lại là chuyện khác.

::: figure fig:abs-single-ion-is-an-assumption {fig=p7-14-single-ion-is-an-assumption width=1}
Cái gì được đo, và giả định bước vào ở chỗ nào. Tổng cho một muối thì chắc chắn. Để chia nó thành những phần sạch, phải có người chọn một quy tắc mà không thí nghiệm nào trên chính muối ấy kiểm tra được. Một phép đo qua một mặt nước thật thì không cần quy tắc nào, nhưng khi đó lớp da của nước nằm trong cả hai phần.
:::

Người ta đã tìm ra ba cánh cửa dẫn đến bước cuối.

1. *Qua thuỷ ngân.* Bạn cần công thoát của thuỷ ngân, hiệu điện thế ngoài giữa thuỷ ngân và một dung dịch, và thế của chính thuỷ ngân ấy so với hydrogen. Mỗi thứ trong ba thứ này là một hiệu mà dụng cụ đo với tới được. Tổng của chúng là $E_\mathrm{abs}$ [@wikipediaabsoluteelectrode2026]. Cánh cửa này cho $4{,}44 \pm 0{,}02$ V. Khi đó giá trị của $\alpha$ trong dòng thứ nhất của ta suy ra từ @eq:abs-cycle. Vậy dòng thứ nhất của ta không phải một chứng cứ thứ hai cho 4,44 V. Nó chính là phép đo ấy, đọc từ phía bên kia.
2. *Qua những nhóm nhỏ.* Bạn xét các ion trong một chất khí, mỗi ion chỉ giữ vài phân tử nước, cả ion dương lẫn ion âm, rồi nhờ một giả định mà kéo hiệu giữa chúng sang trường hợp có nhiều nước. Cách này cho −1104,5 kJ/mol, với độ không đảm bảo chừng 8 kJ/mol [@stroh2026].
3. *Qua một máy tính.* Bạn để một chương trình đưa một proton vào một hộp nước, thật chậm, và cộng dồn công. Năm 2025 một nhóm được $4{,}42 \pm 0{,}09$ V [@jinnouchi2025a].

Cánh cửa thứ ba có một câu chuyện. Bản in đầu tiên ghi 4,52 V. Vài tháng sau, các tác giả in một bản đính chính. Trong một số hạng nhỏ dành cho sự rung của proton, lôgarit cơ số mười đã lọt vào chỗ của $\ln$. Chỗ ấy đáng giá 0,1 eV [@jinnouchi2025a]. Bạn đã từng mắc lỗi này, và chúng tôi cũng vậy. Điều đáng kể là nửa sau của câu chuyện: có người đã xem lại, và bản đính chính nằm đó cho mọi người đọc.

::: example ex:abs-kilojoules (Một năng lượng phải tốt đến mức nào?)
Giá trị 4,44 V đi kèm ±0,02 V. Đó là bao nhiêu kilôjun? $0{,}02\times96{,}485 = \qty{1.9}{kJ/mol}$.

Và theo chiều ngược lại: ±8 kJ/mol là $8/96{,}485 = \qty{0.08}{V}$. Vậy giá trị 4,28 V là $4{,}28 \pm 0{,}08$ V. Hai con số cách nhau hai bước như thế. Rủi ro thông thường hiếm khi gây ra chừng ấy.
:::

::: figure fig:abs-check-sign-of-a-step {fig=p7-14-check-sign-of-a-step width=0.9}
Cho câu 2. Năm bước và một cột trống để ghi dấu.
:::

::: check chk:a-round-trip-through-empty-space
1. Thế tuyệt đối của một điện cực đồng có hai đầu nào?
2. Hãy điền dấu vào @fig:abs-check-sign-of-a-step. Hệ phải trả (+) hay được nhận (−)?
3. Trong @eq:abs-cycle không có lời nào về platinum. Vì sao không?
4. Có người quên khoản 1,7 kJ/mol cho hai cách của spin. $E_\mathrm{abs}$ sai đi bao nhiêu? Bạn có nhận ra không?
:::
