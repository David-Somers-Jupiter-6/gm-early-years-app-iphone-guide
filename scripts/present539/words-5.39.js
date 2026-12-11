/* ===================== Version 5.39: David's words ===================== */
var PARTS=[
 {title:'Your app account', sub:'What you need to know',
  pts:[
   {ic:'carer', t:'The account is for the child’s [mother or primary carer].'},
   {ic:'badge', t:'We call this person the [account holder].'},
   {ic:'lock',  t:'Only the account holder can sign in, with [their own NHS login].'},
   {ic:'nobody',t:'[Nobody else] can sign in for you, not even a partner or relative.'}],
  qs:[
   {q:'Who can sign in to the GM Early Years App?',
    o:[{t:'Anyone in the family',r:'no'},
       {t:'The account holder (the child’s mother or primary carer)',r:'yes'}],
    r:{yes:{k:'ok',h:'That’s right',p:'Only the account holder can sign in.',b:[['carry']]},
       no:{k:'wn',h:'Not quite',p:'Only the account holder can sign in. That is the child’s mother or primary carer.',b:[['again','Try again']]}}},
   {q:'Will you sign in to the App yourself?',
    o:[{t:'Yes, I will sign in myself',r:'yes'},
       {t:'No, someone else will sign in for me',r:'no'}],
    r:{yes:{k:'ok',h:'Good',p:'You will sign in with your own NHS login.',b:[['carry']]},
       no:{k:'wn',h:'Only the account holder can sign in',p:'If you are helping someone, they need to sign in themselves, with their own NHS login. You can go through this guide together.',
           b:[['link','Someone else signing in',GUIDE+'#s4-2'],['again','Change answer'],['carry']]}}}]},
 {title:'Your NHS login', sub:'What you need to know',
  pts:[
   {ic:'login', t:'You sign in to the GM Early Years App with [an NHS login].'},
   {ic:'finger',t:'It must be [your own] NHS login, not a partner’s or relative’s.'},
   {ic:'webok', t:'Your NHS login must [work on its own] before you use it for the App.'},
   {ic:'code',  t:'You sign in with your [email], [password] and a [security code].'}],
  qs:[
   {q:'Do you have your own NHS login?',
    o:[{t:'Yes, I have my own NHS login',r:'yes'},
       {t:'No, not yet',r:'no'},
       {t:'I’m not sure',r:'unsure'}],
    r:{yes:{k:'ok',h:'Good',p:'You will use it to sign in to the App.',b:[['carry']]},
       no:{k:'wn',h:'You need an NHS login first',p:'Set up your own NHS login. Then come back to this guide.',
           b:[['link','How to set up an NHS login',GUIDE+'#s4-setup'],['again','Change answer'],['carry']]},
       unsure:{k:'wn',h:'Let’s find out',p:'If you sign in to the NHS App, you already have an NHS login. You can also try signing in on the NHS login website.',
           b:[['ext','Try signing in','https://settings.login.nhs.uk/'],['again','Change answer'],['carry']]}}},
   {q:'Can you sign in to your NHS login?',
    o:[{t:'I’ll check that I can sign in to my NHS login account now…',r:'check'},
       {t:'Yes, I’ve checked. It works.',r:'yes'},
       {t:'No, I can’t sign in',r:'cannot'}],
    r:{check:{k:'in',h:'Check it now',steps:['Tap Open NHS login.','Sign in with your email, password and security code.','Then come back to this page.'],
           b:[['ext','Open NHS login','https://settings.login.nhs.uk/'],['go','It worked','worked'],['go','I can’t sign in','cannot']]},
       worked:{k:'ok',h:'Great, it works',p:'You’re ready for the next part.',b:[['carry']]},
       yes:{k:'ok',h:'Great',p:'You’re ready for the next part.',b:[['carry']]},
       cannot:{k:'wn',h:'This is common, and it can be fixed',p:'The NHS login Help Centre can help. Only NHS login can see or change your NHS login account.',
           b:[['link','What to do next',GUIDE+'#s4-cannot'],['again','Change answer'],['carry']]}}}]}
];
var AG={k:'GM Early Years App',h:'Before you start',p:['Two things to know before you sign in.','Part 1 done. Now part 2.','Well done. You’ve finished both parts.']};

