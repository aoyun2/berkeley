-- CS 61A Week 13 exercises: solutions. Tables are in ../exercises/data.sql.

-- E1. List the titles of books with more than 260 pages, longest first. Books with the same number of pages are ordered by title.
create table e1 as
  select title from books where pages > 260 order by pages desc, title;

-- E2. For each author with at least two books, list the author, the number of their books (n) and the total number of pages of those books (total), ordered by author.
create table e2 as
  select author, count(*) as n, sum(pages) as total from books
    group by author having count(*) >= 2 order by author;

-- E3. Each loan records a member and a title; the author is in the books table. List the member, title and author of every loan.
create table e3 as
  select member, l.title, author from loans as l join books as b on l.title = b.title;

-- E4. Two different books are a pair when they have the same author. List every such pair once, with the alphabetically earlier title in the column first and the other in second.
create table e4 as
  select a.title as first, b.title as second from books as a, books as b
    where a.author = b.author and a.title < b.title;

-- E5. A member's total is the sum of the days of all their loans. Return the member with the largest total, and that total. If several members tie, return the alphabetically first one.
create table e5 as
  select member, sum(days) as total from loans group by member order by total desc, member limit 1;

-- E6. List the authors whose books were borrowed by at least two different members (a member who borrows two books by the same author counts once).
create table e6 as
  select author from books as b join loans as l on b.title = l.title
    group by author having count(distinct member) >= 2;

-- E7. The decade of a year is the year rounded down to a multiple of 10, so 1965 is in the decade 1960. List each decade in which some book was published, with the number of books from that decade (n), oldest decade first.
create table e7 as
  select year/10*10 as decade, count(*) as n from books group by decade order by decade;

-- E9 (table e8). List, alphabetically, the titles of books that were never borrowed. The query must still work when a loan has a NULL title.
create table e8 as
  select b.title from books as b where not exists (select 1 from loans as l where l.title = b.title) order by b.title;

-- E10 (challenge, table e10). For each member, find the author whose books that member borrowed for the most days in total, adding up the days of all the member's loans of that author's books. If several authors tie for a member, give the alphabetically first one. List member and author, ordered by member. A member none of whose loans matches a book does not appear.
create table e10 as
  with totals as (
    select member, author, sum(days) as d from loans, books
      where loans.title = books.title group by member, author)
  select t.member, min(t.author) as author
    from totals as t,
         (select member, max(d) as best from totals group by member) as m
    where t.member = m.member and t.d = m.best
    group by t.member order by t.member;

-- E11 (challenge, table e11). Two different members are reading partners when there are at least two different titles that both of them borrowed. A member who borrowed the same title twice still shares only that one title. List every pair of reading partners once, with the alphabetically earlier member in the column first and the other in second.
create table e11 as
  select a.member as first, b.member as second
    from loans as a, loans as b
    where a.title = b.title and a.member < b.member
    group by a.member, b.member
    having count(distinct a.title) >= 2;
