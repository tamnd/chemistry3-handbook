---
title: Đếm từ đầu nào?
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/08-chains-and-branches/03-count-from-the-right-end.md
source_hash: 200177b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã tìm ra mạch. Bây giờ mỗi nhánh cần một địa chỉ, và địa chỉ trên mạch là một con số. Nhưng mạch có hai đầu, và bạn có thể bắt đầu từ đầu nào cũng được. Với 3-methylpentane thì không khác gì: carbon thứ ba trong năm carbon nằm ở giữa, đếm từ phía nào cũng vậy. Với octane của trụ bơm thì có khác. Ai quyết định đầu nào mang số 1?

## Hai chiều {#sec:chn-directions}

::: definition def:chn-locant (Số chỉ vị trí) {lean="none: một quy ước về tên gọi"}
**Số chỉ vị trí** là con số trong tên cho biết một nhóm nằm ở carbon nào của mạch chính. Các carbon được đánh số từ đầu này đến đầu kia của mạch, không bỏ cách số nào.
:::

@fig:chn-both-ways có octane của trụ bơm, đánh số từ bên trái và đánh số từ bên phải. Các nhánh vẫn ở chỗ cũ, chỉ có số của chúng thay đổi: nhánh ở carbon $k$ đếm từ đầu này thì nằm ở carbon $6 - k$ đếm từ đầu kia, và trong một mạch $n$ carbon là $n + 1 - k$.

::: figure fig:chn-both-ways {fig=f4-08-number-both-ways width=1 interactive=locant-chooser}
Một phân tử, đánh số theo cả hai chiều. Nếu hình chuyển động được, hãy đổi đầu bắt đầu đếm, và thử cả hai mạch dài hơn.
:::

Vậy với cùng những nhánh ấy, ta có hai bộ số: 2,2,4 và 2,4,4. Mỗi nhánh có một số riêng, nên bộ của ba nhánh có ba số, dù hai trong ba số bằng nhau. Người vẽ theo bộ nào cũng ra đúng phân tử. Vậy sao không cho phép cả hai?

Hãy nghĩ đến bảng tra cứu ở cuối sách. Một cuốn sổ tay, một cơ sở dữ liệu hay một nhà kho dành cho mỗi chất một mục, xếp theo tên. Nếu bạn tìm ở 2,4,4 mà mục ấy nằm ở 2,2,4 thì bạn sẽ tưởng là không có chất ấy. Để tra cứu được, mỗi phân tử nên có một tên, và vì thế ta cần một quy tắc mà ai cũng áp dụng như nhau.

## Chỗ khác nhau đầu tiên {#sec:chn-difference}

Với mỗi chiều, hãy viết các số theo thứ tự từ nhỏ đến lớn. Rồi đặt hai bộ số dưới nhau và so từng cặp, như trong @fig:chn-first-difference.

::: definition def:chn-first-difference (Bộ số chỉ vị trí thấp hơn) {lean="none: một quy ước; thứ tự của các bộ số giống thứ tự của các từ trong từ điển"}
Viết hai bộ số chỉ vị trí, mỗi bộ từ nhỏ đến lớn. Đi đến chỗ đầu tiên mà chúng khác nhau. Bộ có số nhỏ hơn ở chỗ ấy là bộ thấp hơn. Mạch được đánh số theo chiều cho các nhánh bộ số thấp hơn.
:::

::: figure fig:chn-first-difference {fig=f4-08-first-difference width=1}
Hai bộ số, so sánh từ bên trái. Cặp thứ nhất bằng nhau, nên đi tiếp. Cặp thứ hai quyết định, và thế là xong.
:::

Ngày nào bạn cũng dùng thứ tự này. Trong từ điển, "bay" đứng trước "bo", vì chữ cái thứ hai đã quyết định, và chẳng ai so đến chữ thứ ba.

::: example ex:chn-isooctane (Octane của trụ bơm)
*Mạch.* Khung có năm đầu mút. Đường dài nhất từ đầu mút này đến đầu mút kia có năm carbon: *pent*. Có vài đường dài năm carbon, nhưng đường nào cũng có ba nhánh một carbon, nên tất cả cho cùng một tên.

*Hai chiều.* Từ bên trái, các nhánh nằm ở 2, 2 và 4. Từ bên phải, chúng nằm ở 2, 4 và 4.

*So sánh.* Số thứ nhất bằng nhau. Số thứ hai là 2 và 4, và 2 nhỏ hơn.

*Tên.* Ba nhóm methyl là *trimethyl*, vậy đây là 2,2,4-trimethylpentane.

*Kiểm tra.* Năm carbon với ba carbon là tám. Là pentane nếu tính theo mạch, là octane nếu đếm tất cả.
:::

Tên 2,4,4-trimethylpentane sai ở đâu? Không sai ở phân tử. Nếu vẽ theo nó, bạn được đúng cái khung ấy, và một chương trình đổi tên thành hình vẽ cũng thế. Một cái tên sai vẫn có thể dẫn bạn đến đúng chai. Nó cũng có thể giấu chai ấy đi, vì trong bảng tra cứu, mục ấy nằm ở một con số khác. Các nhà hoá học vẫn dùng những tên nằm ngoài quy tắc, và ở trụ bơm người ta dùng một cái như thế suốt ngày. Điều không được làm là đi tìm chúng ở sai chỗ.

Trong nhà kho, bạn sẽ hay gặp chữ *isooctane* cho chất lỏng này. Theo thói quen cũ, "iso" nghĩa là mạch có một nhóm methyl ở ngay cạnh đầu mút, và như thế phải là 2-methylheptane, một chất khác trong 18 chất. Cái tên của octane ở trụ bơm đã phá thói quen ấy, rồi ở lại luôn [@wikipediaoctane2026].

## Tổng là một cái bẫy {#sec:chn-sum}

Có thể bạn sẽ nghe một quy tắc ngắn hơn: cộng các số của mỗi chiều rồi lấy tổng nhỏ hơn. Với octane của ta thì được, vì $2 + 2 + 4 = 8$ nhỏ hơn $2 + 4 + 4 = 10$. Khi cả phân tử có không quá mười carbon, quy tắc ấy không bao giờ chọn sai đầu; chúng tôi đã cho một chương trình so mọi trường hợp. Rồi bạn gặp một phân tử như trong @fig:chn-sum-trap.

::: figure fig:chn-sum-trap {fig=f4-08-lowest-sum-trap width=1}
Một mạch mười carbon với ba nhóm methyl. Tổng của các số và chỗ khác nhau đầu tiên không cho cùng một kết quả, và quy tắc là chỗ khác nhau đầu tiên.
:::

::: example ex:chn-sum-trap (Mười bảy thắng mười sáu)
*Hai chiều.* Từ bên trái, các nhánh nằm ở 2, 7 và 8. Từ bên phải, chúng nằm ở $11 - 8 = 3$, $11 - 7 = 4$ và $11 - 2 = 9$.

*Theo tổng.* $2 + 7 + 8 = 17$ và $3 + 4 + 9 = 16$. Tổng sẽ chọn đầu bên phải.

*Theo quy tắc.* Hai số đầu là 2 và 3. Chúng khác nhau, và 2 nhỏ hơn. Đầu bên trái thắng ngay từ cái nhìn đầu tiên, và tên là 2,7,8-trimethyldecane.
:::

Trong hai quy tắc, có cái nào hợp với hoá học hơn không? Không. Cả hai chẳng liên quan gì đến cách phân tử hoạt động. Chỗ khác nhau đầu tiên là quy tắc vì người ta đã thống nhất như thế [@favre2014], và nó có một điều tiện: bạn dừng ngay khi hai số khác nhau, và không bao giờ phải làm tính cộng.

Quy tắc còn bỏ ngỏ một trường hợp. Nếu hai bộ số bằng nhau, mà hai nhánh khác nhau tranh nhau số nhỏ hơn thì sao? Hãy lấy một mạch bảy carbon có một nhóm ethyl và một nhóm methyl ở carbon 3 và 4. Từ đầu kia, các số là 4 và 5, nên không có gì để tranh. Nhưng hãy đặt hai nhóm ở 3 và 5. Từ đầu nào bộ số cũng là 3,5. Mục sau giải quyết chuyện này bằng bảng chữ cái.

::: check chk:chn-locants
1. Một mạch bảy carbon có các nhóm methyl ở carbon 3, 5 và 5, đếm từ bên trái. Từ bên phải thì các số là gì? Bộ nào đúng?
2. Bộ nào thấp hơn: 2,3,6 hay 2,4,4? Còn tổng thì nói gì?
3. Gọi tên các phân tử b, f và g trong @fig:chn-ten-chains.
4. Vì sao số chỉ vị trí của một nhánh trong alkane không bao giờ là 1?
5. Hãy sửa tên 4-methylhexane. Tên ấy có vẽ ra đúng phân tử không?
:::
