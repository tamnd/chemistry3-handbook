---
title: Những mạch dài từ một carbon
source: content/T4-industrial-chemistry/12-methanol-and-acetic-acid/05-chains-from-one-carbon.md
source_hash: 2fc40e0d
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu có thể nối hai nguyên tử carbon (cacbon) trên một kim loại, sao không phải là ba? Sao không phải là hai mươi? Năm 1925 ở Mülheim, Franz Fischer và Hans Tropsch cho carbon monoxide (cacbon oxit) và hydrogen (hiđro) chạy qua sắt và cobalt (coban), và tìm thấy một thứ dầu trông như dầu mỏ. Đó không phải là một chất. Đó là *tất cả* các chất, từ methane (metan) đến sáp [@wikipediafischertropsch2026].

## Một cơ hội cho mỗi bước {#sec:mtl-one-chance}

Trên cobalt hoặc sắt, carbon monoxide bị xé rời. Những mảnh có một nguyên tử carbon và ít hydrogen nằm trên kim loại. Một mạch lấy một mảnh và dài thêm một. Hoặc nó lấy một nguyên tử hydrogen và rời đi. Sau mỗi bước nó lại có sự lựa chọn ấy (@fig:mtl-chain-grows-by-one).

::: figure fig:mtl-chain-grows-by-one {fig=t4-12-chain-grows-by-one width=1}
Ở mỗi độ dài, một mạch hoặc nhận thêm một nguyên tử carbon, với xác suất α, hoặc rời kim loại. Bên dưới là phần tính theo số mạch khi α = 0,76: số mạch ở mỗi độ dài bằng 0,76 lần số mạch ở độ dài ngay trước nó.
:::

Bây giờ hãy mạnh dạn. Chúng ta nói rằng mạch không biết mình dài bao nhiêu. Một mạch có ba nguyên tử carbon và một mạch có ba mươi có cùng xác suất dài thêm. Chúng ta gọi xác suất ấy là $\alpha$. Khi đó một con số phải định ra cả hỗn hợp.

::: proposition prop:mtl-chain-share (Phần của một độ dài mạch) {lean="none: một tích các xác suất và một tổng"}
Mỗi mạch nhận thêm một nguyên tử carbon với xác suất $\alpha$ hoặc rời đi với xác suất $1-\alpha$, dù nó dài bao nhiêu. Khi đó các mạch có $n$ nguyên tử carbon chiếm phần này của khối lượng:
$$ w_n = n\,(1-\alpha)^2\,\alpha^{\,n-1} . $$ {#eq:mtl-chain-share}
:::

::: derivation
Một mạch kết thúc với $n$ nguyên tử carbon khi nó dài thêm $n-1$ lần rồi dừng. Xác suất của điều đó là $\alpha^{n-1}(1-\alpha)$. Đây là phần tính theo *số* mạch.

Một mạch có $n$ nguyên tử carbon nặng gấp $n$ lần một mạch có một nguyên tử carbon, nếu ta tính mỗi nguyên tử là $\ce{CH2}$ và quên đi hai nguyên tử hydrogen ở hai đầu. Vì vậy phần khối lượng của nó tỉ lệ với $n\,\alpha^{n-1}(1-\alpha)$. Độ dài trung bình là $1/(1-\alpha)$. Chia cho nó, bạn có công thức.
:::

Có thể bạn đã gặp dòng này rồi. Trong Tập M1 nó là phân bố Flory cho các chuỗi của một chất dẻo, với một chữ cái khác (@def:flr-flory-distribution). Ở đó một liên kết được tạo ra hay không được tạo ra, ở đây một mạch dài thêm hay dừng lại. *Sự ngẫu nhiên không hỏi người ta dùng nó vào việc gì.*

## Nhiều xăng nhất {#sec:mtl-most-petrol}

::: example ex:mtl-one-number (Ba nhà máy)
Xăng có những mạch dài khoảng 5 đến 11 nguyên tử carbon, và sáp có những mạch trên 20. Hãy đặt ba giá trị của $\alpha$ vào @eq:mtl-chain-share, rồi cộng từng nhóm lại. Mọi con số là phần trăm của khối lượng.

| $\alpha$ | C1 | C2 đến C4 | C5 đến C11 | C12 đến C20 | trên C20 |
| :-- | --: | --: | --: | --: | --: |
| 0,50 | 25 | 56 | 18 | 0 | 0 |
| 0,76 | 6 | 29 | 48 | 15 | 2 |
| 0,95 | 0 | 2 | 10 | 17 | 72 |

*Nhìn lại.* Với $\alpha = 0{,}76$, nhóm xăng được 48 phần trăm, và không $\alpha$ nào khác cho nhiều hơn. Lúc nào hơn một nửa sản phẩm cũng là thứ khác.
:::

::: figure fig:mtl-one-number-decides {fig=t4-12-one-number-decides width=1 interactive=mtl-one-number-decides}
Năm nhóm theo xác suất dài thêm. Một con số làm cả năm cùng xê dịch. Trên màn hình bạn trượt nó và xem từng mạch một. Tính từ công thức.
:::

::: figure fig:mtl-forty-eight-percent {fig=t4-12-forty-eight-percent width=1}
Trường hợp tốt nhất cho xăng, từng độ dài mạch một, ở α = 0,76. Các cột màu xanh mòng két là C5 đến C11 và cộng lại thành 48 phần trăm. Tính ra.
:::

Vậy không chất xúc tác nào làm việc theo cách này có thể chỉ làm ra xăng. Đó là một câu nặng, vì nó không nói "chưa". Nó suy ra từ một xác suất như nhau cho mọi độ dài. Các nhà máy sống với điều đó thế nào? Họ đi vòng qua quy luật. Họ chọn một $\alpha$ lớn, gần 0,95, và làm ra chủ yếu là sáp. Rồi một chất xúc tác thứ hai bẻ sáp thành những mảnh có độ dài mong muốn. *Họ không ngắm vào giữa. Họ làm quá đi rồi cắt.*

Methane là một ngoại lệ. Hỗn hợp thật có nhiều methane hơn công thức nói, vì trên kim loại, một nguyên tử carbon đơn lẻ sống khác một mạch. Còn nickel (niken) cho nhiều methane đến mức không ai dùng nó ở đây [@wikipediafischertropsch2026].

Quá trình này đã được dùng ở những nơi thiếu dầu mỏ mà không thiếu than: ở Đức trong Chiến tranh thế giới thứ hai, và ở Nam Phi từ những năm 1950. Nhà máy lớn nhất ngày nay đứng ở Secunda, Nam Phi. Ở Qatar có một nhà máy làm 140 000 thùng mỗi ngày từ khí thiên nhiên [@wikipediafischertropsch2026].

::: check chk:chains-from-one-carbon
1. $\alpha$ là bao nhiêu nếu một nửa số mạch rời đi ngay sau nguyên tử carbon đầu tiên?
2. Một chất xúc tác cho độ dài trung bình là 10 nguyên tử carbon. $\alpha$ của nó là bao nhiêu?
3. "Chúng tôi đã tìm ra một chất xúc tác loại này cho 80 phần trăm xăng." Bạn hỏi điều gì?
:::
