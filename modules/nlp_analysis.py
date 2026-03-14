"""
spaCy NLP Analysis Module
Performs comprehensive speech analysis including grammar, vocabulary, fluency, and filler word detection
"""

import spacy
from collections import Counter
import re

class SpeechAnalyzer:
    def __init__(self, model="en_core_web_sm"):
        """Initialize spaCy model"""
        print(f"Loading spaCy model: {model}...")
        try:
            self.nlp = spacy.load(model)
        except OSError:
            print(f"Model {model} not found. Attempting to download...")
            try:
                # Use spacy's built-in download with link
                import subprocess
                import sys
                result = subprocess.run(
                    [sys.executable, "-m", "spacy", "download", model],
                    capture_output=True,
                    text=True
                )
                print(result.stdout)
                
                # After download, try loading by the full package name
                try:
                    # Try with underscores replaced by dashes (package name format)
                    package_name = model.replace('_', '-')
                    self.nlp = spacy.load(package_name)
                except:
                    # Try original name one more time
                    self.nlp = spacy.load(model)
            except Exception as e:
                print(f"✗ Failed to download model: {e}")
                print(f"Please run manually: python -m spacy download {model}")
                print("Then restart the application.")
                raise
        print("✓ spaCy model loaded successfully")
        
        # Filler words dictionary
        self.filler_words = {
            "um", "uh", "uhm", "umm", "er", "ah", "like", "you know", 
            "basically", "actually", "literally", "kind of", "sort of",
            "i mean", "you see", "well", "so", "right", "okay", "ok"
        }
        
        # Advanced vocabulary (example set - can be expanded)
        self.advanced_words = {
            "furthermore", "consequently", "nevertheless", "moreover", "therefore",
            "subsequently", "specifically", "particularly", "significantly", "considerably",
            "demonstrate", "illustrate", "emphasize", "establish", "facilitate",
            "implement", "analyze", "comprehensive", "substantial", "beneficial"
        }
    
    def analyze(self, transcript, duration=None):
        """
        Main analysis function - performs complete speech analysis
        
        Args:
            transcript: Text transcript from speech
            duration: Audio duration in seconds
            
        Returns:
            Complete analysis dictionary with metrics and detected issues
        """
        doc = self.nlp(transcript)
        
        # Perform all analyses
        grammar_issues = self._analyze_grammar(doc)
        vocabulary_metrics = self._analyze_vocabulary(doc)
        sentence_complexity = self._analyze_sentence_complexity(doc)
        filler_analysis = self._analyze_filler_words(transcript, doc)
        fluency_metrics = self._calculate_fluency(doc, duration)
        
        # Calculate aggregate metrics
        total_words = len([token for token in doc if not token.is_punct])
        total_sentences = len(list(doc.sents))
        
        # Grammar error rate
        grammar_error_count = len(grammar_issues)
        grammar_error_rate = (grammar_error_count / total_sentences * 100) if total_sentences > 0 else 0
        
        # Filler frequency per 100 words
        filler_frequency = (filler_analysis["total_count"] / total_words * 100) if total_words > 0 else 0
        
        return {
            "metrics": {
                "total_words": total_words,
                "total_sentences": total_sentences,
                "grammar_error_rate": round(grammar_error_rate, 2),
                "grammar_accuracy": round(100 - grammar_error_rate, 2),
                "filler_frequency": round(filler_frequency, 2),
                "lexical_diversity": vocabulary_metrics["lexical_diversity"],
                "advanced_vocab_ratio": vocabulary_metrics["advanced_vocab_ratio"],
                "avg_sentence_length": sentence_complexity["avg_sentence_length"],
                "sentence_complexity_score": sentence_complexity["complexity_score"],
                "words_per_minute": fluency_metrics["words_per_minute"],
                "repetition_score": vocabulary_metrics["repetition_score"]
            },
            "issues": {
                "grammar_errors": grammar_issues,
                "filler_words_detected": filler_analysis["instances"],
                "repeated_words": vocabulary_metrics["repeated_words"],
                "sentence_fragments": self._detect_sentence_fragments(doc)
            }
        }
    
    def _analyze_grammar(self, doc):
        """
        Detect grammar issues using dependency parsing and POS tagging
        """
        issues = []
        
        for sent in doc.sents:
            sent_text = sent.text.strip()
            
            # Check subject-verb agreement
            subjects = [token for token in sent if "subj" in token.dep_]
            verbs = [token for token in sent if token.pos_ == "VERB"]
            
            for subj in subjects:
                for verb in verbs:
                    # Basic agreement checking
                    if subj.head == verb:
                        # Singular subject with plural verb or vice versa
                        if self._check_agreement_error(subj, verb):
                            issues.append({
                                "type": "subject_verb_agreement",
                                "sentence": sent_text,
                                "issue": f"'{subj.text}' and '{verb.text}' may not agree",
                                "position": sent.start_char
                            })
            
            # Check for missing articles
            nouns = [token for token in sent if token.pos_ == "NOUN" and token.tag_ == "NN"]
            for noun in nouns:
                if noun.i > 0:
                    prev_token = doc[noun.i - 1]
                    # Singular countable noun without article
                    if prev_token.pos_ not in ["DET", "PRON"] and not prev_token.text.lower() in ["a", "an", "the"]:
                        # Check if it's likely a missing article case
                        if self._needs_article(noun):
                            issues.append({
                                "type": "missing_article",
                                "sentence": sent_text,
                                "issue": f"Possible missing article before '{noun.text}'",
                                "position": noun.idx
                            })
            
            # Check for repeated words
            words = [token.text.lower() for token in sent if not token.is_punct]
            for i in range(len(words) - 1):
                if words[i] == words[i + 1]:
                    issues.append({
                        "type": "repeated_word",
                        "sentence": sent_text,
                        "issue": f"Repeated word: '{words[i]}'",
                        "position": sent.start_char
                    })
            
            # Check for wrong tense patterns (simplified)
            tense_issues = self._check_tense_consistency(sent)
            issues.extend(tense_issues)
        
        return issues
    
    def _check_agreement_error(self, subj, verb):
        """Check for subject-verb agreement errors"""
        # Simplified agreement checking
        singular_subj = subj.tag_ in ["NN", "NNP", "PRP"] and subj.text.lower() in ["he", "she", "it"]
        plural_subj = subj.tag_ in ["NNS", "NNPS"] or subj.text.lower() in ["they", "we"]
        
        # VBZ is singular present (speaks), VBP is plural present (speak)
        singular_verb = verb.tag_ == "VBZ"
        plural_verb = verb.tag_ == "VBP"
        
        if singular_subj and plural_verb:
            return True
        if plural_subj and singular_verb:
            return True
        
        return False
    
    def _needs_article(self, noun):
        """Determine if a noun likely needs an article"""
        # This is a simplified check
        # Exclude proper nouns, plural nouns, and mass nouns
        if noun.tag_ in ["NNP", "NNPS", "NNS"]:
            return False
        # Common mass nouns that don't need articles
        mass_nouns = {"water", "air", "information", "advice", "furniture", "equipment"}
        if noun.text.lower() in mass_nouns:
            return False
        return True
    
    def _check_tense_consistency(self, sent):
        """Check for tense consistency issues"""
        issues = []
        verbs = [token for token in sent if token.pos_ == "VERB"]
        
        if len(verbs) >= 2:
            tenses = [v.tag_ for v in verbs]
            # Check for mixed tenses (simplified)
            past_tenses = {"VBD", "VBN"}
            present_tenses = {"VBZ", "VBP", "VBG"}
            
            has_past = any(t in past_tenses for t in tenses)
            has_present = any(t in present_tenses for t in tenses)
            
            if has_past and has_present and len(verbs) > 2:
                issues.append({
                    "type": "tense_inconsistency",
                    "sentence": sent.text.strip(),
                    "issue": "Possible tense inconsistency detected",
                    "position": sent.start_char
                })
        
        return issues
    
    def _analyze_vocabulary(self, doc):
        """Analyze vocabulary richness and diversity"""
        words = [token.text.lower() for token in doc if token.is_alpha and not token.is_stop]
        total_words = len(words)
        unique_words = len(set(words))
        
        # Lexical diversity (Type-Token Ratio)
        lexical_diversity = round((unique_words / total_words * 100) if total_words > 0 else 0, 2)
        
        # Advanced vocabulary count
        advanced_count = sum(1 for word in words if word in self.advanced_words)
        advanced_vocab_ratio = round((advanced_count / total_words * 100) if total_words > 0 else 0, 2)
        
        # Find repeated words (appearing more than 3 times)
        word_counts = Counter(words)
        repeated_words = [{"word": word, "count": count} 
                         for word, count in word_counts.items() if count > 3]
        repeated_words.sort(key=lambda x: x["count"], reverse=True)
        
        # Repetition score (higher = more repetitive)
        repetitions = sum(count - 1 for count in word_counts.values() if count > 1)
        repetition_score = round((repetitions / total_words * 100) if total_words > 0 else 0, 2)
        
        return {
            "lexical_diversity": lexical_diversity,
            "advanced_vocab_ratio": advanced_vocab_ratio,
            "repeated_words": repeated_words[:10],  # Top 10
            "repetition_score": repetition_score
        }
    
    def _analyze_sentence_complexity(self, doc):
        """Analyze sentence complexity and structure"""
        sentences = list(doc.sents)
        sentence_lengths = [len([t for t in sent if not t.is_punct]) for sent in sentences]
        
        avg_sentence_length = round(sum(sentence_lengths) / len(sentence_lengths) if sentence_lengths else 0, 2)
        
        # Calculate parse tree depth (measure of complexity)
        depths = []
        for sent in sentences:
            max_depth = max([self._get_token_depth(token) for token in sent], default=0)
            depths.append(max_depth)
        
        avg_depth = round(sum(depths) / len(depths) if depths else 0, 2)
        
        # Classify sentences
        simple_sentences = sum(1 for d in depths if d <= 3)
        compound_sentences = len(sentences) - simple_sentences
        
        compound_ratio = round((compound_sentences / len(sentences) * 100) if sentences else 0, 2)
        
        # Complexity score (0-100, based on length and depth)
        complexity_score = min(100, round(avg_sentence_length * 2 + avg_depth * 5, 2))
        
        return {
            "avg_sentence_length": avg_sentence_length,
            "avg_parse_depth": avg_depth,
            "simple_sentences": simple_sentences,
            "compound_sentences": compound_sentences,
            "compound_ratio": compound_ratio,
            "complexity_score": complexity_score
        }
    
    def _get_token_depth(self, token):
        """Calculate depth of token in dependency tree"""
        depth = 0
        current = token
        while current.head != current:
            depth += 1
            current = current.head
        return depth
    
    def _analyze_filler_words(self, transcript, doc):
        """Detect and count filler words"""
        text_lower = transcript.lower()
        
        instances = []
        total_count = 0
        filler_counts = Counter()
        
        # Check single-word fillers
        for token in doc:
            if token.text.lower() in self.filler_words:
                instances.append({
                    "filler": token.text.lower(),
                    "position": token.idx,
                    "context": self._get_context(doc, token.i)
                })
                filler_counts[token.text.lower()] += 1
                total_count += 1
        
        # Check multi-word fillers
        multi_word_fillers = {"you know", "i mean", "you see", "kind of", "sort of"}
        for filler in multi_word_fillers:
            count = text_lower.count(filler)
            if count > 0:
                filler_counts[filler] += count
                total_count += count
        
        return {
            "total_count": total_count,
            "instances": instances[:20],  # Limit to first 20
            "summary": dict(filler_counts.most_common(10))
        }
    
    def _get_context(self, doc, token_idx, window=3):
        """Get context around a token"""
        start = max(0, token_idx - window)
        end = min(len(doc), token_idx + window + 1)
        return " ".join([doc[i].text for i in range(start, end)])
    
    def _detect_sentence_fragments(self, doc):
        """Detect incomplete sentences (fragments)"""
        fragments = []
        
        for sent in doc.sents:
            # Check if sentence has a main verb
            has_verb = any(token.pos_ == "VERB" for token in sent)
            has_subject = any("subj" in token.dep_ for token in sent)
            
            sent_text = sent.text.strip()
            word_count = len([t for t in sent if not t.is_punct])
            
            # Fragment if: no verb, no subject, or very short
            if word_count > 2 and (not has_verb or not has_subject):
                fragments.append({
                    "sentence": sent_text,
                    "reason": "Missing " + ("verb" if not has_verb else "subject"),
                    "position": sent.start_char
                })
        
        return fragments
    
    def _calculate_fluency(self, doc, duration):
        """Calculate fluency metrics"""
        total_words = len([token for token in doc if not token.is_punct])
        
        # Words per minute
        if duration and duration > 0:
            words_per_minute = round(total_words / (duration / 60), 2)
        else:
            words_per_minute = 0
        
        # Sentence continuity score (based on conjunction usage)
        conjunctions = [token for token in doc if token.pos_ == "CCONJ" or token.pos_ == "SCONJ"]
        total_sentences = len(list(doc.sents))
        
        continuity_score = round((len(conjunctions) / total_sentences * 100) if total_sentences > 0 else 0, 2)
        
        return {
            "words_per_minute": words_per_minute,
            "sentence_continuity_score": continuity_score
        }
