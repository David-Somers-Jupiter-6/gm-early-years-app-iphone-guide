/* ===================== Version 5.40: rewritten words (plain English, shorter, says why) ===================== */
var PARTS=[
 {title:'The account holder', sub:'4 things to know',
  pts:[
   {ic:'carer', t:'Your Health Visiting team sets up the account for the child’s [mother or main carer].'},
   {ic:'badge', t:'This person is the [account holder].'},
   {ic:'lock',  t:'The App shows [private health information], so only the account holder can sign in.'},
   {ic:'nobody',t:'[No one else] can sign in for you. Not a partner. Not a relative.'}],
  qs:[
   {q:'A partner wants to sign in to the App on their own phone. Can they?',
    o:[{t:'Yes, with the account holder’s details',r:'no'},
       {t:'No, only the account holder can sign in',r:'yes'}],
    r:{yes:{k:'ok',h:'That’s right',p:'Only the account holder can sign in, with their own NHS login.',b:[['carry']]},
       no:{k:'wn',h:'Not quite',p:'Only the account holder can sign in. NHS login details must never be shared.',b:[['again','Try again']]}}},
   {q:'Are you the account holder?',
    o:[{t:'Yes, it’s my account',r:'yes'},
       {t:'No, I’m helping someone',r:'no'},
       {t:'I’m not sure',r:'unsure'}],
    r:{yes:{k:'ok',h:'Good',p:'So you will sign in, with your own NHS login.',b:[['carry']]},
       no:{k:'wn',h:'They need to sign in themselves',p:'Only the account holder can sign in. You can go through this guide together.',
           b:[['link','Someone else signing in',GUIDE+'#s4-2'],['again','Change answer'],['carry']]},
       unsure:{k:'wn',h:'Let’s find out',p:'If you are the child’s mother or main carer, it is probably your account. Your Health Visiting team can tell you.',
           b:[['link','Find your Health Visiting team',GUIDE+'#hv'],['again','Change answer'],['carry']]}}}]},
 {title:'Your own NHS login', sub:'4 things to know',
  pts:[
   {ic:'login', t:'You sign in to the App with an [NHS login].'},
   {ic:'finger',t:'It must be [your own]. A partner’s or relative’s will not work.'},
   {ic:'webok', t:'[Check it works] on the NHS login website first.'},
   {ic:'code',  t:'To sign in, you need your [email], [password] and a [security code] sent by text.'}],
  qs:[
   {q:'Do you have your own NHS login?',
    o:[{t:'Yes, I have my own',r:'yes'},
       {t:'No, not yet',r:'no'},
       {t:'I’m not sure',r:'unsure'}],
    r:{yes:{k:'ok',h:'Good',p:'You will use it to sign in to the App.',b:[['carry']]},
       no:{k:'wn',h:'You need an NHS login first',p:'Set up your own NHS login. Then come back to this guide.',
           b:[['link','How to set up an NHS login',GUIDE+'#s4-setup'],['again','Change answer'],['carry']]},
       unsure:{k:'wn',h:'Let’s find out',p:'If you sign in to the NHS App, you already have an NHS login. You can also try signing in on the NHS login website.',
           b:[['ext','Try signing in','https://settings.login.nhs.uk/'],['again','Change answer'],['carry']]}}},
   {q:'Have you checked that it works?',
    o:[{t:'I’ll check it now',r:'check'},
       {t:'Yes, it works',r:'yes'},
       {t:'No, I can’t sign in',r:'cannot'}],
    r:{check:{k:'in',h:'Check it now',steps:['Tap Open NHS login.','Sign in with your email, password and security code.','Come back here when you’re done.'],
           b:[['ext','Open NHS login','https://settings.login.nhs.uk/'],['go','It worked','worked'],['go','I can’t sign in','cannot']]},
       worked:{k:'ok',h:'Great, it works',p:'You’re ready for the next part.',b:[['carry']]},
       yes:{k:'ok',h:'Great',p:'You’re ready for the next part.',b:[['carry']]},
       cannot:{k:'wn',h:'This is common, and it can be fixed',p:'The NHS login Help Centre can help. Only NHS login can see or change your NHS login account.',
           b:[['link','What to do next',GUIDE+'#s4-cannot'],['again','Change answer'],['carry']]}}}]}
];
var AG={k:'GM Early Years App',h:'Before you sign in',p:['Two short parts. About 2 minutes.','Part 1 done. Next, your NHS login.','Well done. You’ve finished both parts.']};

