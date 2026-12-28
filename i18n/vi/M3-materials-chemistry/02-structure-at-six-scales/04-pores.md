---
title: Lỗ rỗng
source: content/M3-materials-chemistry/02-structure-at-six-scales/04-pores.md
source_hash: 37999860
translator: agent:vi-2026-12
reviewed_by: ""
---
Hãy nhỏ một giọt nước lên lưng một viên ngói cũ. Giọt nước thấm vào và biến mất. Trên cái chén tráng men, giọt nước nằm yên. Cả hai đều làm bằng đất sét nung. Viên ngói có những lỗ mà bạn không nhìn thấy.

## Hai loại lỗ {#sec:spo-two-kinds-of-holes}

Nhiều chất rắn đã bắt đầu là bột: ngói, gạch, chén, thân trắng của bugi. Các hạt bột được ép lại rồi lớn dính vào nhau. Một phần khoảng trống giữa chúng ở lại.

::: definition def:spo-porosity (Độ xốp) {lean="none: một định nghĩa"}
*Lỗ rỗng* là một chỗ trống trong chất rắn, lớn hơn nguyên tử rất nhiều. **Độ xốp** $p$ là phần thể tích của các lỗ rỗng. Với khối lượng riêng $\rho$ của miếng vật liệu, và khối lượng riêng $\rho_\mathrm{full}$ của cùng chất rắn ấy khi không có lỗ rỗng, ta có
$$ p = 1-\frac{\rho}{\rho_\mathrm{full}} . $$ {#eq:spo-porosity}
:::

Tìm ra công thức này rất nhanh. Các lỗ rỗng không nặng gì, hoặc gần như thế. Nếu chất rắn chiếm phần $1-p$ của thể tích, thì miếng vật liệu chỉ có bấy nhiêu phần của khối lượng riêng đầy đủ.

Chỗ thiếu đúng một nguyên tử thì không phải là lỗ rỗng. Đó là một nút khuyết, và M2 đã nói về nó (@def:vac-vacancy).

Bây giờ hãy hỏi ai vào được. Lỗ rỗng *hở* có đường ra bên ngoài. Nước, không khí và bụi bẩn tìm được nó. Lỗ rỗng *kín* có vách ở mọi phía. Cái cân thấy hai loại như nhau, còn nước thì phân biệt được.

::: figure fig:spo-open-and-closed-pores {fig=m3-02-open-and-closed-pores width=1}
Cùng một miếng, lúc khô và sau khi ngâm. Nước đã lấp đầy các lỗ hở. Các lỗ kín vẫn trống. Trên một mặt cắt phẳng, lỗ có đường ra vẫn có thể trông như lỗ kín.
:::

## Từ khối lượng đến một tỉ lệ {#sec:spo-mass-to-share}

Việc này không cần kính hiển vi. Bạn cần một cái cân, một cái thước và khối lượng riêng của chất rắn đặc. Con số ấy tính được từ ô mạng, vì ô mạng của tinh thể không chứa lỗ rỗng.

::: example ex:spo-pores (Một tấm trắng)
*Cho biết.* Một tấm alumina, $\ce{Al2O3}$, có khối lượng riêng 3,60 g/cm³. Alumina không có lỗ rỗng là 3,987 g/cm³ [@wikipediaaluminiumoxide2026].

*Độ xốp.* $p = 1-3{,}60/3{,}987 = 0{,}097$. Vậy 9,7 phần trăm của tấm ấy là lỗ.

*Chắc đến mức nào?* Tấm dày 4,0 mm, và bạn đọc số này với sai số 0,1 mm. Đó là 2,5 phần trăm của bề dày, nên khối lượng riêng cũng có sai số 2,5 phần trăm. Độ xốp là $10 \pm 2$ phần trăm.

*Nhìn lại.* Hiệu nhỏ của hai số lớn bao giờ cũng kém chắc chắn. Với một miếng gần đặc hoàn toàn, cái thước là không đủ. Khi đó người ta cân nó trong nước, như Archimedes hẳn đã làm.
:::

::: figure fig:spo-density-to-pores {fig=m3-02-density-to-pores width=1}
Độ xốp theo khối lượng riêng, với alumina. Đó là một đường thẳng, từ chất rắn đặc đến chỗ không còn gì. Vòng tròn là tấm trắng trong ví dụ.
:::

::: example ex:spo-two-weighings (Một viên gạch lát trước và sau khi ngâm)
*Cho biết, số tự nghĩ ra.* Một viên gạch lát có thể tích 100 cm³. Khi khô nó nặng 200,0 g, và sau một ngày trong nước nó nặng 214,0 g. Bản thân chất rắn có 2,60 g/cm³.

*Tất cả lỗ rỗng.* Khối lượng riêng là 2,000 g/cm³, nên $p = 1-2{,}000/2{,}60 = 0{,}23$.

*Lỗ hở.* Viên gạch đã hút 14,0 g nước. Đó là 14,0 cm³, tức 0,14 của thể tích.

*Lỗ kín.* Phần còn lại, $0{,}23-0{,}14 = 0{,}09$, chưa bao giờ gặp nước.

*Nhìn lại.* Riêng lần cân thứ hai không nói gì về các lỗ kín. Phải có cả hai lần mới kể hết câu chuyện. Và nếu một ít không khí còn kẹt trong lỗ hở, thì phần của lỗ hở lớn hơn 0,14.
:::

## Một lỗi, hay một công việc? {#sec:spo-fault-or-job}

Lỗ rỗng có xấu không? Hãy hỏi chi tiết ấy phải làm gì.

::: figure fig:spo-pores-by-design {fig=m3-02-pores-by-design width=1}
Bốn vật và lỗ rỗng của chúng. Trong cái lọc, lỗ rỗng chính là công việc. Trong viên gạch chúng giữ nhiệt, trong xương chúng bớt khối lượng, trong tấm xốp chúng làm cả hai việc.
:::

Cái lọc không có lỗ hở thì chỉ là hòn đá. Tấm xốp giữ ấm cho căn nhà cần những lỗ kín, vì không khí không đi lại được thì dẫn rất ít nhiệt. Xương có nhiều khoang bên trong, và nhẹ đi ở những chỗ ít lực đi qua. Nhưng trong một tấm phải chịu tải, lỗ rỗng là nơi bắt đầu của vết nứt (Chương 4). Trong cái chén phải đựng trà, chỉ một lối thông qua thành chén đã là quá nhiều.

Với vài công việc, ngay cả một phần trăm cũng là quá nhiều. Ống đèn của loại đèn đường vàng kiểu cũ làm bằng alumina gần như không có lỗ rỗng, để ánh sáng đi qua được [@wikipediatransparentceramics2026]. Mỗi lỗ rỗng hắt ánh sáng sang bên, giống như mỗi bọt khí trong bọt của một con sóng. Bọt sóng trắng, dù trong đó chỉ có nước và không khí. Tấm alumina trắng cũng trắng vì lẽ ấy.

Vậy về lỗ rỗng, hãy ghi lại ba điều chứ không phải một: bao nhiêu phần trăm, hở hay kín, và lớn cỡ nào.

::: figure fig:spo-check-which-floats {fig=m3-02-check-which-floats width=1 kind=table}
Dành cho câu hỏi đầu tiên bên dưới. Ba hòn đá, đều cùng một chất rắn có 2,50 g/cm³. Các con số do chúng tôi nghĩ ra.
:::

::: check chk:pores
1. Hòn đá nào trong @fig:spo-check-which-floats nổi trên nước? Độ xốp của mỗi hòn là bao nhiêu?
2. Một tuần sau, hòn đá nổi vẫn còn nổi. Điều đó nói gì về các lỗ rỗng của nó?
3. Cửa sổ cần kính trong, bức tường cần gạch giữ ấm. Với thứ nào thì 20 phần trăm lỗ kín là một món quà, và vì sao với thứ kia đó là một lỗi?
:::
