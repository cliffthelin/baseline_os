# python3 Documentation
## Man Page (python3)
```
PYTHON(1) General Commands ManualPYTHON(1)

NAME
       python  -  an interpreted, interac‐
       tive,  object-oriented  programming
       language

SYNOPSIS
       python  [ -B ] [ -b ] [ -d ] [ -E ]
       [ -h ] [ -i ] [ -I ]
	      [ -m module-name ] [ -q ]	 [
       -O ] [ -OO ] [ -P ] [ -s ] [ -S ] [
       -u ]
	      [	 -v ] [ -V ] [ -W argument
       ] [ -x ] [ -X option ] [ -?  ]
	      [	   --check-hash-based-pycs
       default | always | never ]
	      [	 --help ] [ --help-env ] [
       --help-xoptions ] [ --help-all ]
	      [ -c command | script | -	 ]
       [ arguments ]

DESCRIPTION
       Python  is an interpreted, interac‐
       tive,  object-oriented  programming
       language	 that  combines remarkable
       power with very clear syntax.   For
       an  introduction	 to programming in
       Python, see  the	 Python	 Tutorial.
       The  Python Library Reference docu‐
       ments built-in and standard  types,
       constants,  functions  and modules.
       Finally, the Python Reference  Man‐
       ual describes the syntax and seman‐
       tics  of the core language in (per‐
       haps too) much detail.  (These doc‐
       uments may be located via  the  IN‐
       TERNET RESOURCES below; they may be
       installed on your system as well.)

       Python's	 basic	power  can  be ex‐
       tended with your own modules  writ‐
       ten  in	C or C++.  On most systems
       such  modules  may  be  dynamically
       loaded.	 Python	 is also adaptable
       as an extension language for exist‐
       ing applications.  See the internal
       documentation for hints.

       Documentation for installed  Python
       modules	and packages can be viewed
       by running the pydoc program.

COMMAND LINE OPTIONS
       -B     Don't write  .pyc	 files	on
	      import.  See also PYTHONDON‐
	      TWRITEBYTECODE.

       -b     Issue	warnings     about
	      str(bytes_instance),
	      str(bytearray_instance)  and
	      comparing	   bytes/bytearray
	      with  str.  (-bb:	 issue er‐
	      rors)

       -c command
	      Specify the command to  exe‐
	      cute   (see  next	 section).
	      This terminates  the  option
	      list  (following options are
	      passed as arguments  to  the
	      command).

       --check-hash-based-pycs mode
	      Configure	 how Python evalu‐
	      ates the	up-to-dateness	of
	      hash-based .pyc files.

       -d     Turn   on	 parser	 debugging
	      output (for expert only, de‐
	      pending on  compilation  op‐
	      tions).

       -E     Ignore environment variables
	      like  PYTHONPATH and PYTHON‐
	      HOME that modify the  behav‐
	      ior of the interpreter.

       -h ,  -? ,  --help
	      Prints the usage for the in‐
	      terpreter executable and ex‐
	      its.

       --help-env
	      Prints  help  about  Python-
	      specific	environment  vari‐
	      ables and exits.

       --help-xoptions
	      Prints  help about implemen‐
	      tation-specific  -X  options
	      and exits.

       --help-all
	      Prints complete usage infor‐
	      mation and exits.

       -i     When  a  script is passed as
	      first argument or the -c op‐
	      tion is used, enter interac‐
	      tive  mode  after	 executing
	      the  script  or the command.
	      It   does	  not	read   the
	      $PYTHONSTARTUP  file.   This
	      can  be  useful  to  inspect
	      global  variables or a stack
	      trace when a  script  raises
	      an exception.

       -I     Run Python in isolated mode.
	      This also implies -E, -P and
	      -s.    In	   isolated   mode
	      sys.path	contains   neither
	      the  script's  directory nor
	      the user's site-packages di‐
	      rectory. All  PYTHON*  envi‐
	      ronment  variables  are  ig‐
	      nored,  too.   Further   re‐
	      strictions may be imposed to
	      prevent  the  user  from in‐
	      jecting malicious code.

       -m module-name
	      Searches	sys.path  for  the
	      named  module  and  runs the
	      corresponding .py file as	 a
	      script.  This terminates the
	      option list  (following  op‐
	      tions  are  passed  as argu‐
	      ments to the module).

       -O     Remove assert statements and
	      any code conditional on  the
	      value  of __debug__; augment
	      the  filename  for  compiled
	      (bytecode)  files	 by adding
	      .opt-1 before the	 .pyc  ex‐
	      tension.

       -OO    Do  -O and also discard doc‐
	      strings; change the filename
	      for   compiled	(bytecode)
	      files  by	 adding .opt-2 be‐
	      fore the .pyc extension.

       -P     Don't automatically  prepend
	      a potentially unsafe path to
	      sys.path such as the current
	      directory,  the script's di‐
	      rectory or an empty  string.
	      See  also the PYTHONSAFEPATH
	      environment variable.

       -q     Do not print the version and
	      copyright	 messages.   These
	      messages are also suppressed
	      in non-interactive mode.

       -s     Don't  add  user site direc‐
	      tory to sys.path.

       -S     Disable the  import  of  the
	      module site and the site-de‐
	      pendent	manipulations	of
	      sys.path	that  it  entails.
	      Also disable these manipula‐
	      tions  if site is explicitly
	      imported later.

       -u     Force the stdout and  stderr
	      streams  to  be  unbuffered.
	      This option has no effect on
	      the stdin stream.

       -v     Print a message each time	 a
	      module is initialized, show‐
	      ing  the	place (filename or
	      built-in module) from  which
	      it  is  loaded.	When given
	      twice, print a  message  for
	      each  file  that	is checked
	      for  when	 searching  for	 a
	      module.	Also  provides in‐
	      formation on module  cleanup
	      at exit.

       -V ,  --version
	      Prints  the  Python  version
	      number of the executable and
	      exits.   When  given  twice,
	      print more information about
	      the build.

       -W argument
	      Warning	control.  Python's
	      warning machinery by default
	      prints warning  messages	to
	      sys.stderr.

	      The  simplest settings apply
	      a particular action uncondi‐
	      tionally	to  all	  warnings
	      emitted  by  a process (even
	      those that are otherwise ig‐
	      nored by default):

		-Wdefault  # Warn once per
	      call location
		-Werror	    #  Convert	to
	      exceptions
		-Walways    #  Warn  every
	      time
		-Wmodule   # Warn once per
	      calling module
		-Wonce	   # Warn once per
	      Python process
		-Wignore   # Never warn

	      The action names can be  ab‐
	      breviated as desired and the
	      interpreter   will   resolve
	      them to the appropriate  ac‐
	      tion  name. For example, -Wi
	      is the same as -Wignore .

	      The full	form  of  argument
	      is:     action:message:cate‐
	      gory:module:lineno

	      Empty fields match all  val‐
	      ues;  trailing  empty fields
	      may be omitted. For  example
	      -W  ignore::DeprecationWarn‐
	      ing ignores all Deprecation‐
	      Warning warnings.

	      The action field is  as  ex‐
	      plained  above  but only ap‐
	      plies to warnings that match
	      the remaining fields.

	      The message field must match
	      the  whole  printed  warning
	      message; this match is case-
	      insensitive.

	      The  category  field matches
	      the  warning  category  (ex:
	      "DeprecationWarning").  This
	      must be a	 class	name;  the
	      match  test  whether the ac‐
	      tual warning category of the
	      message is a subclass of the
	      specified warning category.

	      The module field matches the
	      (fully-qualified)	    module
	      name;  this  match  is case-
	      sensitive.

	      The lineno field matches the
	      line  number,   where   zero
	      matches all line numbers and
	      is  thus	equivalent  to	an
	      omitted line number.

	      Multiple -W options  can	be
	      given;	when   a   warning
	      matches more  than  one  op‐
	      tion,  the  action  for  the
	      last matching option is per‐
	      formed. Invalid  -W  options
	      are ignored (though, a warn‐
	      ing message is printed about
	      invalid	options	 when  the
	      first warning is issued).

	      Warnings can  also  be  con‐
	      trolled  using  the  PYTHON‐
	      WARNINGS	environment  vari‐
	      able   and   from	 within	 a
	      Python  program  using   the
	      warnings	module.	 For exam‐
	      ple,  the	  warnings.filter‐
	      warnings()  function  can be
	      used to use  a  regular  ex‐
	      pression on the warning mes‐
	      sage.

       -X option
	      Set  implementation-specific
	      option.  The  following  op‐
	      tions are available:

		  -X  faulthandler: enable
	      faulthandler

		  -X showrefcount:  output
	      the  total  reference  count
	      and number of used
		      memory  blocks  when
	      the  program finishes or af‐
	      ter each statement in the
		      interactive   inter‐
	      preter.  This  only works on
	      debug builds

		  -X  tracemalloc:   start
	      tracing  Python memory allo‐
	      cations using the
		      tracemalloc  module.
	      By  default,  only  the most
	      recent frame is stored in a
		      traceback	   of	 a
	      trace.   Use   -X	 tracemal‐
	      loc=NFRAME to start  tracing
	      with a
		      traceback	 limit	of
	      NFRAME frames

		  -X importtime: show  how
	      long  each  import takes. It
	      shows module name,
		      cumulative time (in‐
	      cluding nested imports)  and
	      self time (excluding
		      nested	 imports).
	      Note that its output may	be
	      broken in multi-threaded
		      application. Typical
	      usage  is python3 -X import‐
	      time -c 'import asyncio'

		  -X dev: enable CPython's
	      "development  mode",  intro‐
	      ducing additional runtime
		      checks which are too
	      expensive	 to  be enabled by
	      default. It will not be
		      more  verbose   than
	      the  default  if the code is
	      correct: new warnings are
		      only emitted when an
	      issue is detected. Effect of
	      the developer mode:
			 *   Add   default
	      warning  filter,	as  -W de‐
	      fault
			 *  Install  debug
	      hooks  on memory allocators:
	      see    the    PyMem_SetupDe‐
	      bugHooks()
			   C function
			 *    Enable   the
	      faulthandler module to  dump
	      the  Python  traceback  on a
	      crash
			 * Enable  asyncio
	      debug mode
			 *     Set     the
	      dev_mode	  attribute	of
	      sys.flags to True
			 *  io.IOBase  de‐
	      structor logs close() excep‐
	      tions

		  -X  utf8:  enable  UTF-8
	      mode  for	 operating  system
	      interfaces,  overriding  the
	      default
		      locale-aware   mode.
	      -X  utf8=0  explicitly  dis‐
	      ables  UTF-8 mode (even when
	      it would
		      otherwise	  activate
	      automatically).	       See
	      PYTHONUTF8 for more details

		  -X  pycache_prefix=PATH:
	      enable writing .pyc files to
	      a	 parallel  tree	 rooted at
	      the
		      given directory  in‐
	      stead of to the code tree.

		  -X   warn_default_encod‐
	      ing: enable opt-in Encoding‐
	      Warning for 'encoding=None'

		  -X no_debug_ranges: dis‐
	      able the	inclusion  of  the
	      tables  mapping  extra loca‐
	      tion
		     information      (end
	      line,  start  column  offset
	      and end  column  offset)	to
	      every
		     instruction  in  code
	      objects. This is useful when
	      smaller code objects and pyc
		     files are desired	as
	      well  as suppressing the ex‐
	      tra visual location  indica‐
	      tors
		     when  the interpreter
	      displays tracebacks.

		  -X	       frozen_mod‐
	      ules=[on|off]:   whether	or
	      not frozen modules should be
	      used.
		     The default  is  "on"
	      (or "off" if you are running
	      a local build).

		  -X	  int_max_str_dig‐
	      its=number: limit	 the  size
	      of int<->str conversions.
		     This  helps avoid de‐
	      nial of service attacks when
	      parsing untrusted data.
		     The    default	is
	      sys.int_info.de‐
	      fault_max_str_digits.	 0
	      disables.

       -x     Skip the first line  of  the
	      source.	This  is  intended
	      for  a  DOS  specific   hack
	      only.    Warning:	 the  line
	      numbers  in  error  messages
	      will be off by one!

INTERPRETER INTERFACE
       The interpreter interface resembles
       that of the UNIX shell: when called
       with  standard input connected to a
       tty device, it prompts for commands
       and executes them until an  EOF	is
       read;  when called with a file name
       argument or with a file as standard
       input,  it  reads  and  executes	 a
       script  from that file; when called
       with -c command,	 it  executes  the
       Python  statement(s)  given as com‐
       mand.   Here  command  may  contain
       multiple	 statements  separated	by
       newlines.   Leading  whitespace	is
       significant  in	Python statements!
       In non-interactive mode, the entire
       input is parsed before it  is  exe‐
       cuted.

       If  available,  the script name and
       additional arguments thereafter are
       passed to the script in the  Python
       variable	 sys.argv, which is a list
       of strings (you must  first  import
       sys  to	be able to access it).	If
       no   script    name    is    given,
       sys.argv[0]  is an empty string; if
       -c is  used,  sys.argv[0]  contains
       the string '-c'.	 Note that options
       interpreted  by	the  Python inter‐
       preter itself  are  not	placed	in
       sys.argv.

       In  interactive	mode,  the primary
       prompt is `>>>'; the second  prompt
       (which  appears	when  a command is
       not  complete)	is   `...'.    The
       prompts	can  be changed by assign‐
       ment to sys.ps1	or  sys.ps2.   The
       interpreter  quits when it reads an
       EOF at a prompt.	 When an unhandled
       exception occurs, a stack trace	is
       printed	and control returns to the
       primary prompt; in  non-interactive
       mode,  the  interpreter exits after
       printing the stack trace.  The  in‐
       terrupt signal raises the Keyboard‐
       Interrupt   exception;  other  UNIX
       signals are not caught (except that
       SIGPIPE is  sometimes  ignored,	in
       favor  of  the  IOError exception).
       Error  messages	are   written	to
       stderr.

FILES AND DIRECTORIES
       These are subject to difference de‐
       pending	on local installation con‐
       ventions; ${prefix} and ${exec_pre‐
       fix} are installation-dependent and
       should be interpreted  as  for  GNU
       software; they may be the same.	On
       Debian GNU/{Hurd,Linux} the default
       for both is /usr.

       ${exec_prefix}/bin/python
	      Recommended  location of the
	      interpreter.

       ${prefix}/lib/python<version>
       ${exec_prefix}/lib/python<version>
	      Recommended locations of the
	      directories  containing  the
	      standard modules.

       ${prefix}/include/python<version>
       ${exec_prefix}/include/python<ver‐
       sion>
	      Recommended locations of the
	      directories  containing  the
	      include files needed for de‐
	      veloping	Python	extensions
	      and   embedding  the  inter‐
	      preter.

ENVIRONMENT VARIABLES
       PYTHONSAFEPATH
	      If this is  set  to  a  non-
	      empty string, don't automat‐
	      ically prepend a potentially
	      unsafe path to sys.path such
	      as  the  current	directory,
	      the script's directory or an
	      empty string. See	 also  the
	      -P option.

       PYTHONHOME
	      Change  the  location of the
	      standard	Python	libraries.
	      By  default,  the	 libraries
	      are   searched   in   ${pre‐
	      fix}/lib/python<version> and
	      ${exec_pre‐
	      fix}/lib/python<version>,
	      where	 ${prefix}     and
	      ${exec_prefix} are installa‐
	      tion-dependent  directories,
	      both  defaulting to /usr/lo‐
	      cal.   When  $PYTHONHOME	is
	      set  to  a single directory,
	      its  value   replaces   both
	      ${prefix}	  and  ${exec_pre‐
	      fix}.  To specify	 different
	      values	for   these,   set
	      $PYTHONHOME    to	    ${pre‐
	      fix}:${exec_prefix}.

       PYTHONPATH
	      Augments	the default search
	      path for module files.   The
	      format  is  the  same as the
	      shell's $PATH: one  or  more
	      directory	  pathnames  sepa‐
	      rated by colons.	 Non-exis‐
	      tent     directories     are
	      silently ignored.	  The  de‐
	      fault search path is instal‐
	      lation dependent, but gener‐
	      ally   begins   with  ${pre‐
	      fix}/lib/python<version>
	      (see PYTHONHOME above).  The
	      default search path  is  al‐
	      ways  appended  to  $PYTHON‐
	      PATH.  If a script  argument
	      is given, the directory con‐
	      taining  the  script  is in‐
	      serted in the path in  front
	      of  $PYTHONPATH.	The search
	      path can be manipulated from
	      within a Python  program	as
	      the variable sys.path.

       PYTHONPLATLIBDIR
	      Override sys.platlibdir.

       PYTHONSTARTUP
	      If  this	is  the	 name of a
	      readable	file,  the  Python
	      commands	in  that  file are
	      executed	before	the  first
	      prompt  is  displayed in in‐
	      teractive mode.  The file is
	      executed in  the	same  name
	      space where interactive com‐
	      mands  are  executed so that
	      objects defined or  imported
	      in  it  can  be used without
	      qualification in the  inter‐
	      active   session.	  You  can
	      also  change   the   prompts
	      sys.ps1  and sys.ps2 in this
	      file.

       PYTHONOPTIMIZE
	      If this is  set  to  a  non-
	      empty  string  it is equiva‐
	      lent to  specifying  the	-O
	      option.  If  set to an inte‐
	      ger,  it	is  equivalent	to
	      specifying    -O	  multiple
	      times.

       PYTHONDEBUG
	      If this is  set  to  a  non-
	      empty  string  it is equiva‐
	      lent to  specifying  the	-d
	      option.  If  set to an inte‐
	      ger,  it	is  equivalent	to
	      specifying    -d	  multiple
	      times.

       PYTHONDONTWRITEBYTECODE
	      If this is  set  to  a  non-
	      empty  string  it is equiva‐
	      lent to  specifying  the	-B
	      option  (don't  try to write
	      .pyc files).

       PYTHONINSPECT
	      If this is  set  to  a  non-
	      empty  string  it is equiva‐
	      lent to  specifying  the	-i
	      option.

       PYTHONIOENCODING
	      If  this	is set before run‐
	      ning  the	 interpreter,	it
	      overrides	 the encoding used
	      for stdin/stdout/stderr,	in
	      the  syntax encodingname:er‐
	      rorhandler The  errorhandler
	      part is optional and has the
	      same  meaning  as in str.en‐
	      code. For	 stderr,  the  er‐
	      rorhandler
	       part  is	 ignored; the han‐
	      dler will always	be  ´back‐
	      slashreplace´.

       PYTHONNOUSERSITE
	      If  this	is  set	 to a non-
	      empty string it  is  equiva‐
	      lent  to	specifying  the -s
	      option (Don't add	 the  user
	      site directory to sys.path).

       PYTHONUNBUFFERED
	      If  this	is  set	 to a non-
	      empty string it  is  equiva‐
	      lent  to	specifying  the -u
	      option.

       PYTHONVERBOSE
	      If this is  set  to  a  non-
	      empty  string  it is equiva‐
	      lent to  specifying  the	-v
	      option.  If  set to an inte‐
	      ger,  it	is  equivalent	to
	      specifying    -v	  multiple
	      times.

       PYTHONWARNINGS
	      If this is set to	 a  comma-
	      separated	  string   it	is
	      equivalent to specifying the
	      -W option for each  separate
	      value.

       PYTHONHASHSEED
	      If  this	variable is set to
	      "random", a random value	is
	      used  to	seed the hashes of
	      str and bytes objects.

	      If PYTHONHASHSEED is set	to
	      an integer value, it is used
	      as a fixed seed for generat‐
	      ing  the hash() of the types
	      covered by the hash  random‐
	      ization.	 Its purpose is to
	      allow  repeatable	  hashing,
	      such  as	for  selftests for
	      the interpreter  itself,	or
	      to allow a cluster of python
	      processes to share hash val‐
	      ues.

	      The  integer must be a deci‐
	      mal  number  in  the   range
	      [0,4294967295].	Specifying
	      the  value  0  will  disable
	      hash randomization.

       PYTHONINTMAXSTRDIGITS
	      Limit   the   maximum  digit
	      characters in an	int  value
	      when   converting	  from	 a
	      string and  when	converting
	      an  int  back  to	 a str.	 A
	      value  of	 0  disables   the
	      limit.   Conversions  to	or
	      from bases 2, 4, 8, 16,  and
	      32 are never limited.

       PYTHONMALLOC
	      Set  the Python memory allo‐
	      cators and/or install  debug
	      hooks.  The available memory
	      allocators  are  malloc  and
	      pymalloc.	 The available de‐
	      bug  hooks  are  debug, mal‐
	      loc_debug, and  pymalloc_de‐
	      bug.

	      When  Python  is compiled in
	      debug mode, the  default	is
	      pymalloc_debug and the debug
	      hooks    are   automatically
	      used. Otherwise, the default
	      is pymalloc.

       PYTHONMALLOCSTATS
	      If  set	to   a	 non-empty
	      string,  Python  will  print
	      statistics of  the  pymalloc
	      memory  allocator every time
	      a new pymalloc object  arena
	      is created, and on shutdown.

	      This  variable is ignored if
	      the  $PYTHONMALLOC  environ‐
	      ment  variable  is  used	to
	      force the malloc(3)  alloca‐
	      tor  of the C library, or if
	      Python is configured without
	      pymalloc support.

       PYTHONASYNCIODEBUG
	      If this environment variable
	      is  set	to   a	 non-empty
	      string,	enable	the  debug
	      mode of the asyncio module.

       PYTHONTRACEMALLOC
	      If this environment variable
	      is  set	to   a	 non-empty
	      string, start tracing Python
	      memory allocations using the
	      tracemalloc module.

	      The value of the variable is
	      the maximum number of frames
	      stored  in  a traceback of a
	      trace. For example,  PYTHON‐
	      TRACEMALLOC=1   stores  only
	      the most recent frame.

       PYTHONFAULTHANDLER
	      If this environment variable
	      is  set	to   a	 non-empty
	      string,	  faulthandler.en‐
	      able() is called at startup:
	      install	a   handler    for
	      SIGSEGV,	 SIGFPE,  SIGABRT,
	      SIGBUS and SIGILL signals to
	      dump the Python traceback.

	      This is equivalent to the -X
	      faulthandler option.

       PYTHONEXECUTABLE
	      If this environment variable
	      is set, sys.argv[0] will	be
	      set  to its value instead of
	      the value got through the	 C
	      runtime.	Only  works on Mac
	      OS X.

       PYTHONUSERBASE
	      Defines the user base direc‐
	      tory, which is used to  com‐
	      pute  the	 path  of the user
	      site-packages directory  and
	      installation    paths    for
	      python   -m   pip	   install
	      --user.

       PYTHONPROFILEIMPORTTIME
	      If this environment variable
	      is   set	 to   a	 non-empty
	      string, Python will show how
	      long each import takes. This
	      is  exactly  equivalent	to
	      setting -X importtime on the
	      command line.

       PYTHONBREAKPOINT
	      If this environment variable
	      is set to 0, it disables the
	      default  debugger. It can be
	      set to the callable of  your
	      debugger of choice.

   Debug-mode variables
       Setting these variables only has an
       effect  in a debug build of Python,
       that is, if Python  was	configured
       with  the  --with-pydebug build op‐
       tion.

       PYTHONDUMPREFS
	      If this environment variable
	      is set, Python will dump ob‐
	      jects and	 reference  counts
	      still  alive  after shutting
	      down the interpreter.

AUTHOR
       The  Python  Software   Foundation:
       https://www.python.org/psf/

INTERNET RESOURCES
       Main			  website:
       https://www.python.org/
       Documentation:
       https://docs.python.org/
       Developer  resources:   https://de‐
       vguide.python.org/
       Downloads:
       https://www.python.org/downloads/
       Module		       repository:
       https://pypi.org/
       Newsgroups:	 comp.lang.python,
       comp.lang.python.announce

LICENSING
       Python is distributed under an Open
       Source  license.	 See the file "LI‐
       CENSE" in the Python source distri‐
       bution for information on  terms	 &
       conditions for accessing and other‐
       wise  using  Python  and for a DIS‐
       CLAIMER OF ALL WARRANTIES.

				 PYTHON(1)
```
