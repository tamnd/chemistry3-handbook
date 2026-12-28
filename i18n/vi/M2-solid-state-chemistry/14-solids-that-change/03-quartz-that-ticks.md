---
title: Thạch anh chạy tích tắc
source: content/M2-solid-state-chemistry/14-solids-that-change/03-quartz-that-ticks.md
source_hash: cd204f87
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc đồng hồ rẻ tiền chạy chậm chưa đến một giây mỗi ngày. Bên trong nó, một cái âm thoa thạch anh tí hon rung 32 768 lần mỗi giây. Vì sao lại là thạch anh? Sao không phải âm thoa bằng muối, hay bằng thuỷ tinh? Và nếu nóng lên thì cái âm thoa ấy có còn chạy không?

## Một lực ép và một mũi tên {#sec:flp-push}

Phần đầu của câu trả lời bạn đã gặp ở Tập F7. Hãy ép một tinh thể giữa hai tấm kim loại. Nếu một tấm trở nên dương và tấm kia trở nên âm, thì lực ép đã tạo ra trong tinh thể một *mũi tên* điện tích. Đó là hiện tượng áp điện (@sec:fbd-push).

Không cần tính toán cũng thấy được tinh thể nào làm được việc ấy. Hãy lấy một phép giữ nguyên tinh thể. Nếu nó cũng giữ nguyên lực ép thì nó phải giữ nguyên cả mũi tên, vì chẳng có gì khác đi. Vậy cách làm luôn như nhau: *tìm một phép giữ nguyên tinh thể và lực ép mà lại quay ngược mũi tên.* Nếu có một phép như thế, mũi tên bằng 0.

Phép nghịch đảo qua tâm là một phép như thế với mọi lực ép. Nó đổi chỗ hai lực, nên lực ép trông vẫn như cũ, và nó quay ngược mọi mũi tên. Một tinh thể có tâm thì không cho điện áp, dù bạn ép mạnh đến đâu (@prop:fbd-voltage). Vậy là loại muối, loại khối lập phương của barium titanate (bari titanat), và loại caesium chloride (xesi clorua). Thuỷ tinh cũng bị loại. Nó không có phép nào cả, nhưng trong thuỷ tinh các mũi tên nhỏ chỉ theo mọi hướng, và trong một mẩu lớn chúng cộng lại thành không.

::: figure fig:flp-centre {fig=m2-14-with-a-centre-nothing width=1}
Cùng một lực ép từ trái và từ phải lên ba tinh thể. Ở thạch anh lạnh còn lại một mũi tên. Ở thạch anh nóng và ở muối, quay hình nửa vòng thì tinh thể và lực ép vẫn như cũ, còn mũi tên thì bị quay ngược. Vậy không có mũi tên nào.
:::

## Dạng nóng im lặng {#sec:flp-silent}

Thạch anh lạnh có một trục bậc ba dọc theo tinh thể và ba phép quay nửa vòng quanh các trục ngang, cả thảy sáu phép, và không có tâm. Khi ép một tấm dọc theo một trong ba trục ngang ấy, nó cho 2,31 pC với mỗi niutơn [@aktas2021]. Chiếc đồng hồ sống nhờ con số này (@ex:fbd-quartz-numbers).

Bây giờ hãy đun tấm ấy nóng quá 573 °C. Không có gì nóng chảy và không liên kết nào đứt. Các tứ diện đứng thẳng lên, chỉ thế thôi. Khi bị ép, tấm ấy làm gì?

::: proposition prop:flp-hot-quartz (Thạch anh nóng bị ép dọc theo một trục) {lean="none: suy ra trong ba câu từ các phép của dạng nóng và từ hình ảnh hai lực"}
Thạch anh nóng không cho điện áp khi bị ép dọc theo trục chính, hay dọc theo một trong các trục quay nửa vòng nằm ngang.
:::

::: derivation der:flp-hot-quartz (Thêm một phép là đủ) {lean="none: ba câu về những phép giữ nguyên lực ép, không có phép tính nào"}
Dạng nóng có một trục bậc sáu dọc theo tinh thể. Ba lần quay 60 độ là nửa vòng, vậy dạng nóng có phép quay nửa vòng quanh trục chính. Dạng lạnh không có phép này.

*Lực ép dọc theo x, ngang tinh thể.* Phép quay nửa vòng quanh trục chính đổi chỗ hai lực, nên lực ép vẫn như cũ. Nó quay ngược một mũi tên dọc theo $x$. Khi lạnh, chỉ có mũi tên dọc theo $x$ là được phép, và mọi phép của dạng lạnh vẫn còn đó. Vậy không còn lại gì.

*Lực ép dọc theo trục chính.* Khi lạnh nó đã không cho gì, vì một lí do đến giờ vẫn đúng (@ex:fbd-quartz-numbers).
:::

Vậy các tứ diện nghiêng vài độ là có điện áp, và hết nghiêng thì hết điện áp. Thế thì lực ép nào lên thạch anh nóng cũng vô hiệu sao? Không. Nó vẫn không có tâm. Một lực đẩy chéo, làm lớp này trượt trên lớp kia, vẫn có thể tạo ra mũi tên. Nhưng cái tấm chạy được khi lạnh thì im lặng.

Đây là một ví dụ hay về điều ta học được từ phép đối xứng. Ta không dùng một con số nào về silicon (silic) hay oxygen (oxi). Và ta cũng không nhận được con số nào. *Rằng* điện áp được phép có, các phép cho ta biết. Nó *lớn bao nhiêu* thì phải có người đo.

## Một giây chia thành 32 768 phần {#sec:flp-watch}

Hiệu ứng này cũng chạy ngược chiều. Điện áp làm tinh thể dài ra hoặc ngắn lại một chút. Đặt điện áp lên một cái âm thoa thạch anh thì hai nhánh của nó cong đi. Bỏ điện áp ra thì chúng bật trở lại, và trong lúc rung, chúng tạo ra một điện áp mà một mạch nhỏ đếm được.

::: figure fig:flp-watch {fig=m2-14-watch-crystal width=1}
Ba bước đi vào một chiếc đồng hồ: chiếc đồng hồ, cái âm thoa trong vỏ hộp nhỏ, các tứ diện. Cái âm thoa dài vài milimét. Đừng mở đồng hồ ra, vì viên pin cúc áo của nó nguy hiểm khi trẻ nuốt phải.
:::

Mạch điện làm điều đơn giản nhất có thể làm với một số đếm. Nó chia đôi. Sau lần chia thứ nhất, còn 16 384 nhịp trong một giây, rồi 8192, và cứ thế. Chia đôi mười lăm lần từ 32 768 thì được 1, vì $32\,768 = 2^{15}$ [@wikipediaquartzclock2026].

::: example ex:flp-watch (Mất một nhịp thì sai bao nhiêu)
*Một cái âm thoa mất một nhịp mỗi giây, nên nó rung 32 767 lần chứ không phải 32 768. Sau một ngày đồng hồ sai bao nhiêu, và sau 30 ngày?*

*Tỉ lệ.* $1/32\,768 = 3{,}05\times10^{-5}$, tức 30,5 phần triệu.

*Một ngày* có 86 400 s, nên sai số là $86\,400 \times 3{,}05\times10^{-5} = 2{,}6$ s. Trong 30 ngày thì là 79 s.

*Nhìn lại.* Một chiếc đồng hồ bình thường sai khoảng 15 s trong 30 ngày [@wikipediaquartzclock2026]. Thế là tốt hơn năm lần. Vậy cái âm thoa của nó giữ số đếm đúng đến khoảng một nhịp trong năm giây.
:::

Điều gì có thể làm âm thoa chạy sai? Nhiệt độ. Người ta cắt nó sao cho số đếm có một đỉnh phẳng ở gần 25 °C, xấp xỉ nhiệt độ của cổ tay. Ở cách đỉnh một khoảng $\Delta T$, nó chậm đi 0,035 phần triệu nhân với $(\Delta T)^2$ [@wikipediaquartzclock2026]. Trong ngăn kéo ở 5 °C, đó là $0{,}035\times20^2 = 14$ phần triệu, và đồng hồ chậm 1,2 s mỗi ngày. Vậy hãy đeo nó.

Có một nhiệt độ mà cái âm thoa không bao giờ được trải qua, và bạn biết là nhiệt độ nào. Một tinh thể đã vượt 573 °C rồi trở về thì lại là thạch anh lạnh. Vậy mà nó có thể đã hỏng, không làm đồng hồ được nữa [@wikipediacrystaloscillator2026]. Sao lại thế được, khi mọi thứ đã nghiêng lại như trước? Hãy mang câu hỏi này sang mục tiếp theo.

::: check chk:flp-which-can
::: figure fig:flp-check-can {fig=m2-14-check-which-can width=1}
Một phần của bốn tinh thể. Ở B, ion nhỏ nằm cao hơn chính giữa ô mạng một chút. C và D là hai nguyên tử của một tinh thể cùng các hàng xóm, và ở C mọi nguyên tử đều cùng một loại.
:::

1. Trong bốn tinh thể ở @fig:flp-check-can, tinh thể nào có thể cho điện áp khi bị ép? Hãy tìm tâm trước. Tâm không nhất thiết nằm ở một nguyên tử.
2. Khi được đun nóng, B thành khối lập phương, với ion nhỏ ở chính giữa. Điều đó làm gì với điện áp?
3. Có người ép thạch anh lạnh dọc theo trục chính và không thu được gì. Anh ta nói: "Vậy tinh thể của tôi là thuỷ tinh." Bạn nói gì với anh ta?
4. Vì sao phép nghịch đảo không bao giờ giúp bạn loại một lực ép lên *thạch anh lạnh*?
:::
