---
title: Khí thực
source: content/P1-general-chemistry-the-structure-of-matter/13-the-crowd-in-the-box/06-real-gases.md
source_hash: ab25dffc
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn mua carbon dioxide trong một bình thép 10 L. Đồng hồ chỉ 60 bar, và cửa hàng đang ở 27 °C, tức là 300 K. Bạn được bao nhiêu khí? Định luật nói $n = pV/(RT)$, và đó là 24,1 mol hay 1,06 kg. Bây giờ hãy cân chiếc bình, lúc rỗng và lúc đầy. Khí trong bình nặng 1,82 kg.

Không ai gian lận cả. Chất khí chiếm ít chỗ hơn phần mà định luật cho nó, ít hơn khá nhiều. Cho đến giờ định luật tốt đến mức có thể bạn đã bắt đầu tin nó một cách mù quáng. Vậy hãy đo xem nó đi được đến đâu.

Một thước đo tiện dụng là chỗ mà một mol khí thật sự chiếm, chia cho chỗ mà định luật cho nó, $pV_\mathrm{m}/(RT)$. Khi số này bằng 1 thì định luật đúng. @fig:gas-compression-factor cho thấy số ấy với hai chất khí.

::: figure fig:gas-compression-factor {fig=p1-13-compression-factor width=1}
Chỗ mà chất khí chiếm theo phép đo, chia cho chỗ theo định luật, ở 300 K. (a) Đến 100 bar. (b) Đến 1000 bar. Các điểm là giá trị đo, đã làm trơn [@webbook2026, isotherms at 300 K]. Các đường chấm chấm chỉ để dẫn mắt nhìn.
:::

Gần 1 bar, cả hai chất khí theo đúng định luật. Rồi chúng tách ra. Carbon dioxide tụt xuống dưới đường thẳng: ở 40 bar, nó chiếm 77 phần trăm chỗ mà đáng ra nó phải chiếm. Nó *dễ* nén hơn định luật nói. Nitơ bám đường thẳng đến 100 bar rồi đi lên. Ở 1000 bar, nó chiếm gần gấp đôi chỗ. Nó *khó* nén hơn. Một chất khí đúng như nó vốn có, với những chỗ lệch này, gọi là **khí thực**. Chất khí của định luật là khí lí tưởng.

## Hai điều mà bốn mươi quả cầu không có

Hãy trở lại chiếc hộp của @sec:hits-on-a-wall. Các quả cầu ở đó có hai tính chất mà không phân tử nào có. Chúng là những điểm, không có kích thước. Và chúng không để ý gì đến nhau. @fig:gas-size-and-pull sửa lại cả hai điều.

::: figure fig:gas-size-and-pull {fig=p1-13-size-and-pull width=1 interactive=sticky-balls}
Không theo tỉ lệ: với một chất khí thì các quả cầu này gần nhau quá nhiều. (a) Một quả cầu có kích thước giữ tâm của các quả khác ở ngoài một vòng quanh nó. Quả cầu nét đứt chạm vào quả cầu ở giữa vòng và không đến gần hơn được. (b) Quả cầu bay đến mặt thành có láng giềng ở phía sau mà không có ở phía trước. Lực hút của chúng làm nó chậm lại.
:::

*Kích thước.* Một phân tử cần có chỗ, và các phân tử khác không dùng được chỗ ấy. Vậy khoảng trống tự do nhỏ hơn chiếc hộp. Các quả cầu quay lại mặt thành sớm hơn, và chúng đẩy mạnh hơn định luật nói. Điều này làm chất khí khó nén.

*Lực hút.* Các phân tử ở gần nhau hút nhau một chút. Ở giữa hộp, phân tử có láng giềng ở mọi phía, và các lực hút triệt tiêu nhau. Sát mặt thành thì không như thế. Mọi láng giềng đều ở phía sau, nên phân tử bị giữ lại, và cú va của nó nhẹ hơn. Điều này làm chất khí dễ nén.

Bây giờ bạn đọc được hai đường cong. Trong carbon dioxide ở 300 K, lực hút thắng. Trong nitơ, hai yếu tố gần như bù nhau cho đến 100 bar. Dưới áp suất cao hơn, các phân tử lại gần nhau đến mức kích thước ngày càng có vai trò lớn, và cuối cùng nó thắng ở mọi chất khí.

::: simulation sim:gas-box-of-balls (Có kích thước mà không hút nhau) {sim=gas-box}
Chương trình cho các quả cầu bay trong một chiếc hộp và đếm các cú va của chúng vào thành. Chúng có kích thước, nhưng không hút nhau. Chương trình thử bảy chiếc hộp, từ 6 nm đến 48 nm, và ghi áp suất bên cạnh áp suất theo định luật.

- Làm các quả cầu to lên bằng `-radius 0.5 -ps 2000`. Hãy đoán trước: định luật sai nhiều nhất trong hộp nào, và áp suất quá cao hay quá thấp?
- Làm các quả cầu nhẹ đi bằng `-mass 4`. Trong ba thứ, thứ nào giữ nguyên: số cú va trong một nanô giây, độ mạnh của một cú va, hay áp suất?
- Hãy tìm một bán kính làm áp suất tụt hẳn xuống dưới định luật. Bạn sẽ không tìm được. Những quả cầu này thiếu điều gì mà carbon dioxide có?
:::

## Một phương trình với hai chỗ sửa

Năm 1873, một thầy giáo ở The Hague, Johannes Diderik van der Waals, đưa cả hai chỗ sửa vào định luật, và nhờ đó ông thành tiến sĩ [@nobel1910].

::: model mod:gas-van-der-waals (Chất khí gồm các quả cầu có kích thước và có lực hút) {lean="none: a model of a real gas, compared with measured values"}
- Một mol phân tử lấy mất khoảng chỗ $b$. Chỗ còn lại để bay là $V_\mathrm{m} - b$.
- Lực hút làm áp suất giảm đi $a/V_\mathrm{m}^2$. Khi chỗ chỉ còn một nửa, số phân tử ở gần mặt thành nhiều gấp đôi. Và mỗi phân tử ấy có số láng giềng kéo nó lại cũng nhiều gấp đôi. Tác dụng thành gấp bốn, nên nó tỉ lệ với một chia cho *bình phương* của thể tích.

Khi ấy áp suất của chất khí là
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2}. $$ {#eq:gas-van-der-waals}
:::

Với $a = 0$ và $b = 0$, đây lại là định luật đơn giản. Mỗi chất khí có $a$ và $b$ của riêng mình, và đó là điều mới. Định luật đơn giản không hỏi bạn có chất khí nào. Phương trình này thì hỏi, vì kích thước và lực hút là của phân tử.

::: example ex:gas-real (Carbon dioxide ở bốn mươi bar)
Ở 300 K và 40 bar, một mol carbon dioxide chiếm $V_\mathrm{m} = \qty{0.47855}{L/mol}$ [@webbook2026, carbon dioxide, isotherm at 300 K]. Với thể tích này, ở $T = \qty{300}{K}$, hai phương trình nói gì? Định luật đơn giản cho
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m}} = \qty{52.1}{bar}. $$
Như thế là thừa 30 phần trăm. Với carbon dioxide, $a = \qty{3.66}{L^2 bar/mol^2}$ và $b = \qty{0.0428}{L/mol}$. Phương trình van der Waals cho
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} = \qty{41.3}{bar}. $$
Hãy nhìn hai phần. Kích thước nâng áp suất từ 52,1 lên 57,2 bar, và lực hút lấy đi 16,0 bar. @fig:gas-two-repairs vẽ lần lượt từng phần.
:::

::: figure fig:gas-two-repairs {fig=p1-13-two-repairs width=0.8}
Một mol carbon dioxide trong 0,47855 L ở 300 K: áp suất tính bằng bar theo định luật đơn giản, hai chỗ sửa, và giá trị đo [@webbook2026, carbon dioxide, isotherm at 300 K].
:::

$a$ và $b$ từ đâu ra? Không phải từ điểm trong ví dụ. Trên 304 K, không áp suất nào làm carbon dioxide hoá lỏng được, và ở nhiệt độ ấy, muốn có những giọt đầu tiên phải cần 73,8 bar [@webbook2026, carbon dioxide, critical point]. Hai hằng số được chọn sao cho phương trình đúng ở điểm này. Mọi chỗ còn lại, nó phải tự làm lấy. @fig:gas-ideal-against-real thử nó với năm điểm đo.

::: figure fig:gas-ideal-against-real {fig=p1-13-ideal-against-real width=1 interactive=ideal-against-real}
Carbon dioxide ở 300 K. Các điểm là giá trị đo, đã làm trơn [@webbook2026, isotherm at 300 K]. Đường cong nét đứt là định luật đơn giản. Đường cong nét liền là @eq:gas-van-der-waals với các hằng số trong ví dụ.
:::

Ở thể tích nhỏ nhất, định luật đơn giản sai 43 bar, còn phương trình mới sai 3 bar. Với hai chỗ sửa nhỏ, đó là một bước tiến lớn. Nhưng đừng coi nó là sự thật. Ở 1000 bar, nitơ có 0,0491 L/mol. Hãy đặt số này vào cùng với các hằng số của nitơ, và phương trình nói 1800 bar. Khi các phân tử gần như chạm nhau, hai hằng số là không đủ.

## Khi nào có thể tin định luật đơn giản?

Phần lớn các ngày, định luật đơn giản vẫn là thứ nên dùng. Nó không cần bảng nào, và với không khí trong phòng, nó đúng trong phạm vi một phần mười của một phần trăm. @fig:gas-when-to-trust cho thấy với carbon dioxide thì điều đó dừng ở đâu.

::: figure fig:gas-when-to-trust {fig=p1-13-when-to-trust width=1}
Chỗ mà carbon dioxide chiếm theo phép đo lệch bao nhiêu so với chỗ theo định luật. Xanh lam, có dấu trừ: ít chỗ hơn, vì lực hút thắng. Cam, có dấu cộng: nhiều chỗ hơn, vì kích thước thắng. Ô càng đậm thì lệch càng nhiều. Theo các giá trị riêng lẻ của [@webbook2026].
:::

Hãy đọc các ô từ trái sang phải: áp suất lớn hơn đưa các phân tử lại gần nhau hơn, và độ lệch tăng lên. Hãy đọc từ dưới lên trên: trong chất khí nóng, các phân tử bay nhanh, và cùng một lực hút thì bẻ hướng một phân tử nhanh được ít hơn. Vậy màu xanh lam nhạt dần, và màu cam thế chỗ. Quy tắc để dùng hằng ngày có ba dòng.

- Áp suất thấp và nhiệt độ cao: hãy tin định luật. Chất khí còn xa mới thành chất lỏng.
- Gần điểm mà chất khí hoá lỏng: áp suất sẽ thấp hơn định luật nói.
- Bị nén mạnh: áp suất sẽ cao hơn định luật nói.

Còn một món nợ từ @sec:one-law-for-all-gases. Regnault thấy rằng từ nước đá đến nước sôi, carbon dioxide nở ra nhiều hơn không khí một chút. Bây giờ bạn nói được vì sao. Khi lạnh, lực hút có tác dụng nhiều hơn. Ở 1 atm, carbon dioxide trong nước đá đang tan chiếm ít chỗ hơn 0,67 phần trăm so với phần định luật cho nó, còn trong nước sôi thì chỉ ít hơn 0,23 phần trăm. Lúc đầu nó nhỏ hơn mức đáng có, nên nó nở ra nhiều hơn. Khác biệt bé xíu trong bảng của ông chính là lực hút giữa các phân tử.

Và đó là tin lớn của mục này. Các phân tử hút nhau. Hãy làm lạnh một chất khí, hãy nén nó, và lực hút thắng hẳn: đám đông tụ lại và thành chất lỏng. Nhưng một phân tử carbon dioxide không có điện tích, còn một nguyên tử helium thì chẳng có gì để bám vào nhau. Vậy cái gì hút?

::: check chk:real-gases
1. Ở 300 K và 200 bar, số $pV_\mathrm{m}/(RT)$ của nitơ là 1,06. Chất khí này dễ nén hơn hay khó nén hơn định luật nói? Chỗ sửa nào thắng?
2. Hãy đoán xem chất khí nào có $a$ lớn hơn: chất hoá lỏng ở 4 K hay chất hoá lỏng ở 240 K?
3. Một chất khí có thể tích mol 25 L/mol, và $b$ của nó là 0,04 L/mol. Các phân tử lấy mất bao nhiêu phần của chỗ chứa?
4. Bạn giữ áp suất ở 10 bar và làm nóng carbon dioxide từ 300 K lên 600 K. Định luật đơn giản tốt lên hay kém đi? Vì sao?
:::
