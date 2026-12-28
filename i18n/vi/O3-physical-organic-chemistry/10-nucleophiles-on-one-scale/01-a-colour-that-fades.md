---
title: Một màu đang phai
source: content/O3-physical-organic-chemistry/10-nucleophiles-on-one-scale/01-a-colour-that-fades.md
source_hash: cc14a241
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đo được tốc độ của một cuộc gặp? Bạn phải nhìn thấy một trong hai chất, và phải thấy nó mất đi. Vậy hãy tìm một cation có màu đậm.

## Sáu cation của một họ {#sec:may-family}

Lấy một nguyên tử carbon mang dấu cộng và gắn hai vòng benzene lên nó. Đó là cation diphenylmethyl. Hai vòng giúp nguyên tử carbon mang điện tích, và vì các electron chuyển động được trên cả ion nên nó hấp thụ ánh sáng nhìn thấy. Dung dịch có màu.

::: figure fig:may-family {fig=o3-10-family-of-cations width=1}
Sáu cation của một họ, từ nóng nảy nhất đến điềm tĩnh nhất. Cation nào cũng có cùng một tâm. Chỉ các nhóm ở hai đầu xa của hai vòng là khác nhau. Con số dưới mỗi ion là $E$ của nó, và Mục 10.2 sẽ cho con số ấy một ý nghĩa.
:::

Nhóm của Mayr dựng thang của mình trên các ion như thế. Hãy nhìn @fig:may-family và hỏi vì sao. Từ ion đầu đến ion cuối, cái gì thay đổi, và cái gì vẫn thế?

Các nhóm ở hai đầu xa của hai vòng thay đổi. Một nguyên tử oxygen ở đó cho electron vào vòng, và một nguyên tử nitrogen cho nhiều hơn. Vì vậy dấu cộng được trải ra ngày càng tốt, và ion trở nên điềm tĩnh hơn. Nhưng chỗ mà chất kia tấn công là nguyên tử carbon ở giữa, và ở đó không có gì thay đổi: vẫn hai vòng ấy, nguyên tử hydrogen ấy, khoảng trống ấy. Chất đi vào gặp một *cơn đói* khác nhưng vẫn một *cánh cửa*. Đó là điều người ta mong ở một dãy chất dùng để thử. Nếu đặt những nhóm khác ngay ở cửa, ta sẽ đo hai thứ cùng một lúc.

::: figure fig:may-turn {fig=o3-10-cation-with-two-rings-turn width=1 interactive=cation-with-two-rings-turn}
Ion đơn giản nhất của họ. Hai vòng muốn nằm phẳng, nhưng hai nguyên tử hydrogen của chúng vướng vào nhau. Vì vậy mỗi vòng xoay đi một chút, như cánh của một chân vịt. Trên trang web, bạn xoay được nó và nhìn nguyên tử carbon còn trống từ cả hai phía.
:::

## Từ màu đến một hằng số {#sec:may-trace}

Khi một chất trao cặp electron của mình cho nguyên tử carbon, nguyên tử ấy có bốn láng giềng. Hai vòng không còn nói chuyện với nhau qua nó nữa, và màu biến mất. Thế là ánh sáng cho bạn biết còn lại bao nhiêu cation ([[absorbance|độ hấp thụ]]).

::: figure fig:may-three-views {fig=o3-10-three-views-fading width=1}
Một sự việc nhìn theo ba cách. Mắt thấy một màu mất đi. Các hạt gặp nhau, và nguyên tử carbon có láng giềng thứ tư. Các kí hiệu là hai dòng: một dòng cho cặp chất và một dòng cho tốc độ.
:::

Chất tham gia có mặt với lượng dư nhiều, nên nồng độ của nó hầu như không đổi. Bạn đã biết mẹo này từ Tập P4 (@def:fad-isolation). Khi ấy tốc độ có dạng bậc một,
$$ r = k_\mathrm{obs}\,[\text{cation}], \qquad k_\mathrm{obs} = k\,[\text{chất tham gia}] + k_0. $$ {#eq:may-kobs}
Ở đây $k$ là thứ chúng ta muốn có, hằng số bậc hai của cặp này. Phần nhỏ còn lại $k_0$ là những gì cation làm khi không có chất tham gia, chẳng hạn với dung môi.

::: figure fig:may-trace {fig=o3-10-colour-against-time width=1}
Mô hình của một lần chạy: một đường cong tính ra với $k_\mathrm{obs} = 5{,}3$ s⁻¹, thêm một chút nhiễu do máy tính tạo ra. Cứ sau 0,13 s, một nửa phần màu còn lại lại mất. Lần chạy kết thúc trong khoảng thời gian bạn cần để đọc dòng này.
:::

Một lần chạy cho một $k_\mathrm{obs}$. Nó không nói được phần nào của con số ấy thuộc về chất tham gia. Làm sao tìm ra? Hãy đổi nồng độ, và xem $k_\mathrm{obs}$ có đổi theo không. Trong một bài báo năm 2012, nhóm nghiên cứu cho xem một bộ năm lần chạy như thế với một cation thuộc họ khác [@mayr2012].

::: figure fig:may-kobs {fig=o3-10-constant-against-partner width=1}
Năm lần chạy, một đường thẳng. Các điểm được đọc từ một hình trong bài báo năm 2012, nên mỗi điểm có thể lệch khoảng 0,2 s⁻¹. Độ dốc là hằng số của cặp chất.
:::

::: example ex:may-constant (Từ năm lần chạy đến một hằng số)
*Trong @fig:may-kobs, chất tham gia có 0,010; 0,015; 0,020; 0,025 và 0,030 mol/L, còn $k_\mathrm{obs}$ là 5,4; 7,7; 10,8; 13,2 và 15,7 s⁻¹. $k$ lớn bao nhiêu?*

*Lời giải.* Độ dốc là thứ mà @eq:may-kobs gọi là $k$. Từ điểm đầu đến điểm cuối, nó là $(15{,}7 - 5{,}4)/0{,}020 = 515$. Một đường thẳng qua cả năm điểm cho $522 \pm 13$ L/(mol s), và các tác giả in 523.

*Kiểm tra.* Đường thẳng phải xuất phát gần 0, vì dung môi ít động đến cation này. Nó xuất phát ở $0{,}1 \pm 0{,}3$ s⁻¹. Con số ấy phù hợp với 0.
:::

Điều gì sẽ chứng tỏ bức tranh này sai? Chẳng hạn một đường bị cong. Nếu chất tham gia ghép cặp với cation trước rồi mới nghĩ ngợi, các điểm sẽ nằm ngang dần ở nồng độ cao. Chúng không làm thế, nên không có dấu hiệu nào của một chặng nghỉ như vậy trên đường. (Các điểm chỉ nói được đến thế. Chương 5 nói nhiều hơn về những giai đoạn ẩn mình.)

## Mỗi tốc độ một chiếc đồng hồ {#sec:may-clocks}

Cặp chất trong ví dụ phản ứng được một nửa sau 0,04 đến 0,13 s. Nhiều cặp chậm hơn thế rất nhiều, và nhiều cặp nhanh hơn thế rất nhiều. Một cái máy có đo được tất cả không?

::: figure fig:may-machines {fig=o3-10-which-machine-for-which-speed width=1}
Từ chiếc đồng hồ treo tường đến một dụng cụ cho một phần triệu giây, trên cùng một trục. Các thanh cho thấy mỗi cách dùng tốt cho những chu kì bán huỷ nào. Các ranh giới chỉ là áng chừng.
:::

Không. Nếu chu kì bán huỷ tính bằng phút, một máy đo phổ bình thường và một chiếc đồng hồ là đủ. Với một phần mười giây, người ta cần máy dòng dừng, thứ trộn xong trong khoảng một phần nghìn giây (@def:jum-stopped-flow). Với một phần triệu giây thì không cách trộn nào đủ nhanh, và người ta cần những dụng cụ không phải trộn. Nhóm nghiên cứu đã dùng tất cả các cách ấy, và những lần chạy ngắn nhất trong bài báo năm 2012 diễn ra trong khoảng phần triệu và phần tỉ giây [@mayr2012].

Cũng có một mẹo rẻ tiền hơn. Bạn có thấy nó trong @eq:may-kobs không? Nếu một lần chạy quá nhanh, hãy lấy ít chất tham gia hơn. Giảm nồng độ một nửa thì chu kì bán huỷ dài gấp đôi. Nhưng cách này chỉ giúp được hai hoặc ba luỹ thừa của mười, không hơn, vì chẳng mấy chốc chất tham gia còn quá ít để gọi là dư.

::: figure fig:may-check-trace {fig=o3-10-check-trace width=1}
Hai lần chạy mô hình với một cation và một chất tham gia, cho @chk:may-trace.
:::

::: check chk:may-trace
1. Hãy đọc hai chu kì bán huỷ trong @fig:may-check-trace. Lần nào có nhiều chất tham gia hơn, và nhiều gấp mấy lần?
2. Ở lần 1, chất tham gia có 0,020 mol/L. $k$ lớn bao nhiêu?
3. Một đường thẳng của $k_\mathrm{obs}$ theo nồng độ xuất phát ở 4 s⁻¹ chứ không ở 0. Hãy nêu hai điều mà nó có thể cho biết.
4. Vì sao các nhóm trong @fig:may-family nằm ở hai đầu xa của hai vòng lại là điều tốt cho thang?
:::
